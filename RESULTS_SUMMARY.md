# Pipeline tuning results

Speedups (in parentheses) are relative to `n_jobs=1`. Bold cells mark the lower duration in matching pixi environment pairs with the same Joblib backend; ties are bold in both rows.

## Nystroem + RidgeCV pipeline (BLAS-heavy)

Loaded 20 result file(s) from `results/regression_pipeline_tuning`.

### Intel(R) Xeon(R) Processor (x86_64, 4 logical cores)

Runs: 20 total, 20 successful, 0 failed

<details>
<summary>Full results</summary>

#### All runs

| Pixi env | Joblib backend | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- |
| mkl-freethreading | loky | 10.42s | 7.61s (1.37x) | 4.51s (2.31x) | [22e0db03-4ac4-48b2-895d-f040c1623499](results/regression_pipeline_tuning/20261224T083643_22e0db03-4ac4-48b2-895d-f040c1623499.json) |
| mkl-freethreading | threading | 10.26s | **6.46s (1.59x)** | **3.91s (2.62x)** | [0a03138a-5767-4568-b186-4769b0b9bc88](results/regression_pipeline_tuning/20261224T083621_0a03138a-5767-4568-b186-4769b0b9bc88.json) |
| mkl-gil | loky | **9.60s** | **6.61s (1.45x)** | **4.05s (2.37x)** | [17b8f002-8553-4e17-938d-457d13162dee](results/regression_pipeline_tuning/20261224T083558_17b8f002-8553-4e17-938d-457d13162dee.json) |
| mkl-gil | threading | **9.73s** | 8.91s (1.09x) | 9.03s (1.08x) | [81d9c46c-a0a6-46e8-bc91-4c89439db35e](results/regression_pipeline_tuning/20261224T083530_81d9c46c-a0a6-46e8-bc91-4c89439db35e.json) |
| mkl-tbb-freethreading | loky | 10.42s | 7.27s (1.43x) | 4.68s (2.23x) | [dd4c728c-c49e-42b3-9190-32bfaa502ba0](results/regression_pipeline_tuning/20261224T083822_dd4c728c-c49e-42b3-9190-32bfaa502ba0.json) |
| mkl-tbb-freethreading | threading | 10.60s | **6.57s (1.61x)** | **4.06s (2.61x)** | [4ab7762e-42c8-472e-8830-644d3de972f3](results/regression_pipeline_tuning/20261224T083800_4ab7762e-42c8-472e-8830-644d3de972f3.json) |
| mkl-tbb-gil | loky | **9.55s** | **6.55s (1.46x)** | **4.11s (2.32x)** | [433003b3-3dcc-41e4-8526-2554db8da510](results/regression_pipeline_tuning/20261224T083737_433003b3-3dcc-41e4-8526-2554db8da510.json) |
| mkl-tbb-gil | threading | **9.46s** | 8.78s (1.08x) | 9.20s (1.03x) | [277915bf-15eb-428c-a3e7-d155727e3ef6](results/regression_pipeline_tuning/20261224T083708_277915bf-15eb-428c-a3e7-d155727e3ef6.json) |
| openblas-openmp-freethreading | loky | 10.88s | 7.58s (1.44x) | 4.67s (2.33x) | [2f799f35-0e5d-46fc-a402-f6e3a09ee603](results/regression_pipeline_tuning/20261224T083504_2f799f35-0e5d-46fc-a402-f6e3a09ee603.json) |
| openblas-openmp-freethreading | threading | 10.72s | **6.83s (1.57x)** | **4.08s (2.63x)** | [6c467da0-02c1-4d29-8275-3ce1653fa78a](results/regression_pipeline_tuning/20261224T083441_6c467da0-02c1-4d29-8275-3ce1653fa78a.json) |
| openblas-openmp-gil | loky | **10.03s** | **6.90s (1.46x)** | **4.16s (2.41x)** | [d2282243-1b31-428a-b333-aa6ffa2aaa67](results/regression_pipeline_tuning/20261224T083417_d2282243-1b31-428a-b333-aa6ffa2aaa67.json) |
| openblas-openmp-gil | threading | **10.00s** | 9.34s (1.07x) | 9.15s (1.09x) | [dbff799f-0708-495d-9963-a6e1996cbe2d](results/regression_pipeline_tuning/20261224T083348_dbff799f-0708-495d-9963-a6e1996cbe2d.json) |
| openblas-pthreads-freethreading | loky | 10.71s | 7.73s (1.38x) | 4.64s (2.31x) | [90d78a91-c301-4883-beb2-cc74eb57ca16](results/regression_pipeline_tuning/20261224T083322_90d78a91-c301-4883-beb2-cc74eb57ca16.json) |
| openblas-pthreads-freethreading | threading | 10.72s | **6.90s (1.55x)** | **4.13s (2.59x)** | [f3dd80ba-1d36-4470-a926-03e579f7324f](results/regression_pipeline_tuning/20261224T083259_f3dd80ba-1d36-4470-a926-03e579f7324f.json) |
| openblas-pthreads-gil | loky | **9.90s** | **6.88s (1.44x)** | **4.16s (2.38x)** | [4cc94fc9-4753-4eae-9d45-5935606b9951](results/regression_pipeline_tuning/20261224T083236_4cc94fc9-4753-4eae-9d45-5935606b9951.json) |
| openblas-pthreads-gil | threading | **10.02s** | 9.32s (1.08x) | 9.03s (1.11x) | [c4bb3a48-6f97-48c8-b38d-d01d622ca1f0](results/regression_pipeline_tuning/20261224T083206_c4bb3a48-6f97-48c8-b38d-d01d622ca1f0.json) |
| pypi-freethreading | loky | 10.73s | 7.82s (1.37x) | 4.80s (2.24x) | [a1a6bf30-d0c7-4a78-9793-5373b74359f5](results/regression_pipeline_tuning/20261224T083140_a1a6bf30-d0c7-4a78-9793-5373b74359f5.json) |
| pypi-freethreading | threading | 10.73s | **6.87s (1.56x)** | **4.12s (2.60x)** | [2e5cfd80-abda-4d53-bf2c-710ffabbcb54](results/regression_pipeline_tuning/20261224T083117_2e5cfd80-abda-4d53-bf2c-710ffabbcb54.json) |
| pypi-gil | loky | **9.92s** | **6.95s (1.43x)** | **4.35s (2.28x)** | [00e5afe9-3efc-4a3b-94d4-9027f9cab5c3](results/regression_pipeline_tuning/20261224T083053_00e5afe9-3efc-4a3b-94d4-9027f9cab5c3.json) |
| pypi-gil | threading | **10.14s** | 9.35s (1.09x) | 9.16s (1.11x) | [213bcd4e-a109-478d-8b13-17c16cb4f197](results/regression_pipeline_tuning/20261224T083024_213bcd4e-a109-478d-8b13-17c16cb4f197.json) |


</details>

## HistGradientBoostingRegressor pipeline (OpenMP-heavy)

Loaded 8 result file(s) from `results/hgb_pipeline_tuning`.

### Intel(R) Xeon(R) Processor (x86_64, 4 logical cores)

Runs: 8 total, 8 successful, 0 failed

<details>
<summary>Full results</summary>

#### All runs

| Pixi env | Joblib backend | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- |
| openblas-pthreads-freethreading | loky | 88.39s | 60.71s (1.46x) | 42.09s (2.10x) | [147da03f-0d0e-426e-9a6e-5d8bebf14698](results/hgb_pipeline_tuning/20261224T090315_147da03f-0d0e-426e-9a6e-5d8bebf14698.json) |
| openblas-pthreads-freethreading | threading | 89.08s | **66.13s (1.35x)** | **41.80s (2.13x)** | [e3fdcc2e-1a00-46fe-b04e-4af779802edf](results/hgb_pipeline_tuning/20261224T085954_e3fdcc2e-1a00-46fe-b04e-4af779802edf.json) |
| openblas-pthreads-gil | loky | **85.57s** | **57.67s (1.48x)** | **40.39s (2.12x)** | [d0c28a4b-86f0-4f6f-91e9-5e4c3991b701](results/hgb_pipeline_tuning/20261224T085646_d0c28a4b-86f0-4f6f-91e9-5e4c3991b701.json) |
| openblas-pthreads-gil | threading | **85.33s** | 84.10s (1.01x) | 71.12s (1.20x) | [fe3e77ac-f75b-4b47-a286-183a242f5ac4](results/hgb_pipeline_tuning/20261224T085242_fe3e77ac-f75b-4b47-a286-183a242f5ac4.json) |
| pypi-freethreading | loky | 87.95s | 60.64s (1.45x) | 42.18s (2.09x) | [be4e0188-aa34-49b9-80ff-5bcca5455d51](results/hgb_pipeline_tuning/20261224T084926_be4e0188-aa34-49b9-80ff-5bcca5455d51.json) |
| pypi-freethreading | threading | 89.06s | **67.77s (1.31x)** | **42.37s (2.10x)** | [77a23ca0-f2b2-4e64-90da-b301663dedd8](results/hgb_pipeline_tuning/20261224T084603_77a23ca0-f2b2-4e64-90da-b301663dedd8.json) |
| pypi-gil | loky | **85.15s** | **58.48s (1.46x)** | **41.07s (2.07x)** | [ccdaa827-b828-4f7c-9bd2-5912072aed77](results/hgb_pipeline_tuning/20261224T084254_ccdaa827-b828-4f7c-9bd2-5912072aed77.json) |
| pypi-gil | threading | **85.23s** | 85.13s (1.00x) | 71.04s (1.20x) | [a2b2b239-31dc-4a81-811d-3baa245eca84](results/hgb_pipeline_tuning/20261224T083849_a2b2b239-31dc-4a81-811d-3baa245eca84.json) |


</details>

