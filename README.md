# Parallel scalability of scikit-learn pipelines

The purpose of this repo is to easily collect some performance results for
scikit-learn pipelines in various settings:

- Nested OpenBLAS/OpenMP threading under Python level threads or process;
- GIL Python vs free-threading Python
- pypi packages vs conda-forge packages
- OpenBLAS vs Accelerate vs MKL
- Intel OpenMP vs TBB threading layer for MKL (Linux only)
- pthreads OpenBLAS vs OpenMP OpenBLAS
- Intel/Linux vs Apple M4/macOS
- ...


## Benchmarks

- `regression_pipeline_tuning.py`: BLAS-heavy pipeline (`Nystroem` + `RidgeCV`)
  tuned with `RandomizedSearchCV`.
- `hgb_pipeline_tuning.py`: OpenMP-heavy pipeline (`skrub.TableVectorizer` +
  `HistGradientBoostingRegressor`) tuned with `RandomizedSearchCV`. The dataset
  has numerical and categorical columns with 2 to 326 categories, and the search
  varies `cardinality_threshold` to choose between target encoding, native
  categorical support, or a mix of both.

## Run benchmarks

```
pixi run run-all
pixi run run-all-hgb
```

## Analyze results

```
pixi run -e pypi-gil refresh-results-summary
pixi run -e pypi-gil refresh-hgb-results-summary
```

Browse results: [RESULTS_SUMMARY.md](./RESULTS_SUMMARY.md) and [HGB_RESULTS_SUMMARY.md](./HGB_RESULTS_SUMMARY.md).