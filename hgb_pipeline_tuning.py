"""Tune an OpenMP-heavy pipeline on mixed categorical and numerical data.

Each `RandomizedSearchCV` fit cross-validates a `HistGradientBoostingRegressor`,
which spawns its own OpenMP threads. The CV fits themselves run in parallel with
the selected joblib backend, so this measures how nested OpenMP parallelism
behaves under Python-level threads or processes.
"""

# %%
import argparse
import uuid
import warnings
from datetime import datetime, timezone
from pathlib import Path

import joblib
import numpy as np
import sklearn
from scipy.stats import loguniform
from sklearn.datasets import fetch_openml
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import KFold, RandomizedSearchCV, ShuffleSplit
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import TargetEncoder
from skrub import TableVectorizer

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


def make_hgb_pipeline():
    target_encoder = TargetEncoder(
        target_type="continuous",
        cv=KFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE),
    )
    # Columns with fewer than `cardinality_threshold` unique values are passed
    # through as pandas categories for native HGB support; higher-cardinality
    # columns are target encoded.
    preprocessor = TableVectorizer(
        cardinality_threshold=40,
        low_cardinality="passthrough",
        high_cardinality=target_encoder,
    )
    regressor = HistGradientBoostingRegressor(
        categorical_features="from_dtype",
        max_iter=100,
        # Early stopping would make the duration of the fits less predictable.
        early_stopping=False,
        random_state=RANDOM_STATE,
    )
    return make_pipeline(preprocessor, regressor)


def make_param_distributions():
    return {
        # 1 -> all categorical columns target encoded;
        # MAX_NATIVE_CARDINALITY + 1 -> native HGB support (except >255);
        # intermediate values -> mix of both.
        "tablevectorizer__cardinality_threshold": [
            1,
            3,
            5,
            10,
            20,
            50,
            100,
            MAX_NATIVE_CARDINALITY + 1,
        ],
        "histgradientboostingregressor__learning_rate": loguniform(0.02, 0.3),
        "histgradientboostingregressor__max_leaf_nodes": [15, 31, 63],
        "histgradientboostingregressor__min_samples_leaf": [5, 10, 20, 50, 100, 200],
        "histgradientboostingregressor__l2_regularization": loguniform(1e-3, 1e2),
    }


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--joblib-backend",
        default="loky",
        choices=["loky", "threading", "multiprocessing"],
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
    joblib.parallel_config(backend=args.joblib_backend)
    print(f"Joblib backend: {args.joblib_backend}")
    sklearn.show_versions()

    X, y = load_data(N_SAMPLES)
    pipeline = make_hgb_pipeline()
    param_distributions = make_param_distributions()
    cv = ShuffleSplit(n_splits=3, test_size=0.2, random_state=RANDOM_STATE)

    def fit_search(n_jobs):
        hp_search = RandomizedSearchCV(
            pipeline,
            param_distributions,
            n_iter=N_ITER,
            cv=cv,
            n_jobs=int(n_jobs),
            scoring="r2",
            error_score="raise",
            random_state=RANDOM_STATE,
        )
        return hp_search.fit(X, y).best_score_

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
        extra_packages=("skrub",),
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
