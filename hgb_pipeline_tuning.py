"""Tune an OpenMP-heavy pipeline on mixed categorical and numerical data.

Each Optuna trial cross-validates a `HistGradientBoostingRegressor`, which spawns
its own OpenMP threads. The trials themselves run in parallel with the selected
joblib backend, so this measures how nested OpenMP parallelism behaves under
Python-level threads or processes.
"""

# %%
import argparse
import uuid
import warnings
from datetime import datetime, timezone
from pathlib import Path

import joblib
import numpy as np
import optuna
import sklearn
import skrub
from optuna.samplers import BaseSampler
from skrub import selectors as s
from sklearn.datasets import fetch_openml
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import KFold, ShuffleSplit
from sklearn.preprocessing import TargetEncoder

from benchmark_utils import (
    create_run_record,
    run_scalability_benchmark,
    write_json_result,
)

RESULTS_DIR = Path(__file__).resolve().parent / "results" / "hgb_pipeline_tuning"
BENCHMARK_SCRIPT = Path(__file__).name

# Allstate Claims Severity: 188,318 rows, 14 numerical columns and 116 categorical
# columns with cardinalities ranging from 2 to 326.
OPENML_DATA_ID = 42571
# Large enough for OpenMP to speed up individual fits, small enough to keep the
# full benchmark matrix tractable.
N_SAMPLES = 50_000
N_ITER = 12
# HistGradientBoostingRegressor rejects native categorical features with more
# categories than `max_bins`, which cannot exceed 255.
MAX_NATIVE_CARDINALITY = 255
RANDOM_STATE = 42


class PerTrialRandomSampler(BaseSampler):
    """Random sampler whose suggestions only depend on the trial number.

    The cost of a trial depends on its hyperparameters. Adaptive samplers such as
    TPE, and the reseeding skrub does in worker processes, would make each value of
    `n_jobs` and each backend evaluate different candidates, so that their
    durations could not be compared.
    """

    def __init__(self, seed):
        self.seed = seed

    def infer_relative_search_space(self, study, trial):
        return {}

    def sample_relative(self, study, trial, search_space):
        return {}

    def sample_independent(self, study, trial, param_name, param_distribution):
        entropy = [self.seed, trial.number, *param_name.encode()]
        seed = int(np.random.SeedSequence(entropy).generate_state(1)[0])
        return optuna.samplers.RandomSampler(seed=seed).sample_independent(
            study, trial, param_name, param_distribution
        )


def load_data(n_samples):
    X, y = fetch_openml(data_id=OPENML_DATA_ID, as_frame=True, return_X_y=True)
    X = X.sample(n=n_samples, random_state=RANDOM_STATE)
    y = y.loc[X.index]
    # Replace string categories by integers once and for all: otherwise sequential
    # string processing in the encoders would dominate the duration of each fit.
    categorical_columns = X.select_dtypes(["category", "string", "object"]).columns
    X = X.assign(
        **{
            column: X[column].astype("category").cat.codes.astype("category")
            for column in categorical_columns
        }
    )
    return X.reset_index(drop=True), np.log1p(y.to_numpy(dtype=np.float64))


def make_pipeline(X, y):
    X = skrub.X(X)
    y = skrub.y(y)

    def encode(cols):
        """Target encode `cols` and leave the other categories to the regressor."""
        target_encoder = TargetEncoder(
            target_type="continuous",
            cv=KFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE),
        )
        return X.skb.apply(target_encoder, cols=cols, y=y)

    def encode_from_cardinality(threshold):
        return encode(s.categorical() - s.cardinality_below(threshold))

    features = skrub.choose_from(
        {
            "target_encoding": encode(s.categorical()),
            # Columns above the limit of the regressor still have to be encoded.
            "native": encode_from_cardinality(MAX_NATIVE_CARDINALITY + 1),
            "mixed": skrub.choose_from(
                {
                    str(threshold): encode_from_cardinality(threshold)
                    for threshold in (3, 5, 10, 20, 50, 100)
                },
                name="target_encoding_min_cardinality",
            ).as_data_op(),
        },
        name="categorical_strategy",
    ).as_data_op()

    regressor = HistGradientBoostingRegressor(
        categorical_features="from_dtype",
        max_iter=100,
        # Early stopping would make the duration of the fits less predictable.
        early_stopping=False,
        learning_rate=skrub.choose_float(0.02, 0.3, log=True, name="learning_rate"),
        max_leaf_nodes=skrub.choose_from([15, 31, 63], name="max_leaf_nodes"),
        min_samples_leaf=skrub.choose_int(5, 200, log=True, name="min_samples_leaf"),
        l2_regularization=skrub.choose_float(
            1e-3, 1e2, log=True, name="l2_regularization"
        ),
        random_state=RANDOM_STATE,
    )
    return features.skb.apply(regressor, y=y)


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    # The multiprocessing backend cannot pickle the local function that skrub
    # dispatches to the workers.
    parser.add_argument(
        "--joblib-backend", default="loky", choices=["loky", "threading"]
    )
    parser.add_argument(
        "--no-capture-errors",
        action="store_true",
        help="Do not catch fit errors; let exceptions propagate instead of recording them.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    warnings.filterwarnings(
        "ignore", category=UserWarning, message=".*A worker stopped.*"
    )
    # skrub runs trials with Optuna's own thread pool if this backend is based on
    # threads, and with `joblib.Parallel` otherwise.
    joblib.parallel_config(backend=args.joblib_backend)
    print(f"Joblib backend: {args.joblib_backend}")
    sklearn.show_versions()

    X, y = load_data(N_SAMPLES)
    pipeline = make_pipeline(X, y)
    print(pipeline.skb.describe_param_grid())
    cv = ShuffleSplit(n_splits=3, test_size=0.2, random_state=RANDOM_STATE)

    def fit_search(n_jobs):
        search = pipeline.skb.make_randomized_search(
            backend="optuna",
            sampler=PerTrialRandomSampler(RANDOM_STATE),
            n_iter=N_ITER,
            cv=cv,
            n_jobs=int(n_jobs),
            scoring="r2",
            error_score="raise",
        )
        search.fit(pipeline.skb.get_data())
        print(search.results_.head(3).to_string())
        return search.best_score_

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    run_id = uuid.uuid4()
    results_path = (
        RESULTS_DIR / f"{datetime.now().strftime('%Y%m%dT%H%M%S')}_{run_id}.json"
    )
    run_record = create_run_record(
        run_id=run_id,
        script=BENCHMARK_SCRIPT,
        joblib_backend=args.joblib_backend,
        array_api_namespace="numpy",
        device="cpu",
        max_n_workers=1,
        n_iter=N_ITER,
        cv=cv,
        openml_data_id=OPENML_DATA_ID,
        results_file=results_path.name,
        extra_packages=("skrub", "optuna"),
    )
    run_record["benchmark"]["n_samples"] = N_SAMPLES

    cpu_count = joblib.cpu_count(only_physical_cores=True)
    n_jobs_list = 2 ** np.arange(int(np.log2(cpu_count) + 1))
    print(f"Benchmarking hyper-parameter tuning with n_iter={N_ITER}...")
    run_scalability_benchmark(
        fit_search,
        n_jobs_list,
        run_record,
        capture_errors=not args.no_capture_errors,
    )

    run_record["completed_at"] = datetime.now(timezone.utc).isoformat()
    print(f"Recording results to {results_path} (run_id={run_id})")
    write_json_result(results_path, run_record)


if __name__ == "__main__":
    main()
