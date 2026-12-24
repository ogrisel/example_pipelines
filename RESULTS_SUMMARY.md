# Pipeline tuning results

Speedups (in parentheses) are relative to `n_jobs=1`. The bold cell marks the single fastest absolute duration within each four-row GIL/free-threading × Joblib-backend group.

## Nystroem + RidgeCV pipeline (BLAS-heavy)

Loaded 66 result file(s) from `results/regression_pipeline_tuning`, kept 36 after deduplicating 30 older run(s) with the same hardware/setup.

### Apple M4 (arm64, 10 logical cores)

Runs: 16 total, 16 successful, 0 failed

<details>
<summary>Full results</summary>

#### All runs

| Pixi env | Joblib backend | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | Run |
| --- | --- | --- | --- | --- | --- | --- |
| newaccelerate-freethreading | loky | 5.14s | 5.03s (1.02x) | 3.49s (1.47x) | 2.69s (1.91x) | [2cc82823-5cf4-4b26-9937-2dc0a330e97b](results/regression_pipeline_tuning/20261224T160636_2cc82823-5cf4-4b26-9937-2dc0a330e97b.json) |
| newaccelerate-freethreading | threading | 5.34s | 3.58s (1.49x) | 2.32s (2.30x) | 2.92s (1.83x) | [8a18a4d9-81ed-4345-bfde-afeb06c534ff](results/regression_pipeline_tuning/20261224T160617_8a18a4d9-81ed-4345-bfde-afeb06c534ff.json) |
| newaccelerate-gil | loky | 4.84s | 4.51s (1.07x) | 2.53s (1.91x) | **2.24s (2.16x)** | [c7d77773-52c2-47a1-9342-d07689353ea8](results/regression_pipeline_tuning/20261224T160524_c7d77773-52c2-47a1-9342-d07689353ea8.json) |
| newaccelerate-gil | threading | 4.78s | 4.71s (1.02x) | 4.54s (1.05x) | 4.55s (1.05x) | [45faa322-1cdd-4898-960d-a4623ae119d0](results/regression_pipeline_tuning/20261224T160501_45faa322-1cdd-4898-960d-a4623ae119d0.json) |
| openblas-openmp-freethreading | loky | 6.68s | 4.86s (1.37x) | 3.57s (1.87x) | 4.08s (1.64x) | [71f836f3-b808-4753-b701-dcaf645fde61](results/regression_pipeline_tuning/20261224T160359_71f836f3-b808-4753-b701-dcaf645fde61.json) |
| openblas-openmp-freethreading | threading | 6.89s | 4.14s (1.67x) | 4.60s (1.50x) | 3.41s (2.02x) | [59efa972-185a-4719-9e79-6a8ace848444](results/regression_pipeline_tuning/20261224T160336_59efa972-185a-4719-9e79-6a8ace848444.json) |
| openblas-openmp-gil | loky | 6.57s | 4.83s (1.36x) | 3.29s (2.00x) | **3.13s (2.10x)** | [d805195b-32ac-433a-9da0-2cb6e27f76cc](results/regression_pipeline_tuning/20261224T160253_d805195b-32ac-433a-9da0-2cb6e27f76cc.json) |
| openblas-openmp-gil | threading | 6.61s | 5.49s (1.20x) | 5.92s (1.12x) | 4.95s (1.34x) | [0bd7e651-22c2-4dc6-aa11-9c945c876c5c](results/regression_pipeline_tuning/20261224T160226_0bd7e651-22c2-4dc6-aa11-9c945c876c5c.json) |
| openblas-pthreads-freethreading | loky | 11.12s | 8.49s (1.31x) | 6.20s (1.79x) | 3.76s (2.96x) | [e5c5f04d-889c-4d83-b567-ef6fa1c9c3c5](results/regression_pipeline_tuning/20261224T160131_e5c5f04d-889c-4d83-b567-ef6fa1c9c3c5.json) |
| openblas-pthreads-freethreading | threading | 11.44s | 6.77s (1.69x) | 4.42s (2.59x) | 3.58s (3.20x) | [8a49dd8e-f3b4-4df1-8605-1d4fe76c9a25](results/regression_pipeline_tuning/20261224T160100_8a49dd8e-f3b4-4df1-8605-1d4fe76c9a25.json) |
| openblas-pthreads-gil | loky | 10.46s | 7.85s (1.33x) | 5.04s (2.08x) | **3.11s (3.36x)** | [227fa20a-59c3-4e13-b933-75ec03b0e457](results/regression_pipeline_tuning/20261224T155942_227fa20a-59c3-4e13-b933-75ec03b0e457.json) |
| openblas-pthreads-gil | threading | 10.95s | 11.36s (0.96x) | 6.17s (1.77x) | 5.11s (2.14x) | [3c669c4f-80e5-4a21-af90-f85ce270ab06](results/regression_pipeline_tuning/20261224T155903_3c669c4f-80e5-4a21-af90-f85ce270ab06.json) |
| pypi-freethreading | loky | 5.25s | 4.59s (1.14x) | 3.65s (1.44x) | 2.49s (2.11x) | [8f820ab6-5b5f-4647-afd6-a0b04242b66f](results/regression_pipeline_tuning/20261224T155731_8f820ab6-5b5f-4647-afd6-a0b04242b66f.json) |
| pypi-freethreading | threading | 5.14s | 3.33s (1.54x) | 2.50s (2.05x) | 2.75s (1.87x) | [517589b5-ac81-4637-856a-6789b39a5f6e](results/regression_pipeline_tuning/20261224T155713_517589b5-ac81-4637-856a-6789b39a5f6e.json) |
| pypi-gil | loky | 4.75s | 4.24s (1.12x) | 3.19s (1.49x) | **2.27s (2.09x)** | [e93443ea-84c4-48f8-afc2-ca1291789db9](results/regression_pipeline_tuning/20261224T155600_e93443ea-84c4-48f8-afc2-ca1291789db9.json) |
| pypi-gil | threading | 4.71s | 4.63s (1.02x) | 4.44s (1.06x) | 4.51s (1.04x) | [5a669aaf-3ba4-4992-8ff4-4204e46a3531](results/regression_pipeline_tuning/20261224T155538_5a669aaf-3ba4-4992-8ff4-4204e46a3531.json) |


</details>

### Intel(R) Xeon(R) 6975P-C (x86_64, 64 logical cores)

Runs: 20 total, 20 successful, 0 failed

<details>
<summary>Full results</summary>

#### All runs

| Pixi env | Joblib backend | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mkl-freethreading | loky | 9.01s | 5.48s (1.65x) | 3.32s (2.72x) | 2.26s (3.98x) | 1.86s (4.86x) | 1.74s (5.19x) | 2.24s (4.02x) | [28ac342e-bc7b-486f-839b-f1be0be9b4b9](results/regression_pipeline_tuning/20261224T175505_28ac342e-bc7b-486f-839b-f1be0be9b4b9.json) |
| mkl-freethreading | threading | 9.23s | 5.63s (1.64x) | 3.67s (2.52x) | 4.99s (1.85x) | 7.50s (1.23x) | 9.16s (1.01x) | interrupted | [b7fb58d9-6981-4203-989a-19506e844f51](results/regression_pipeline_tuning/20261224T175402_b7fb58d9-6981-4203-989a-19506e844f51.json) |
| mkl-gil | loky | 6.85s | 4.18s (1.64x) | 2.49s (2.75x) | 1.81s (3.79x) | 1.42s (4.83x) | **1.33s (5.14x)** | 1.70s (4.04x) | [f7822afa-bce4-472e-ab82-cd23c7cb7297](results/regression_pipeline_tuning/20261224T175332_f7822afa-bce4-472e-ab82-cd23c7cb7297.json) |
| mkl-gil | threading | 6.95s | 6.63s (1.05x) | 7.43s (0.93x) | 8.74s (0.80x) | interrupted | interrupted | 8.56s (0.81x) | [789cc67b-abff-49ac-b1f8-35b6a974d3be](results/regression_pipeline_tuning/20261224T175226_789cc67b-abff-49ac-b1f8-35b6a974d3be.json) |
| mkl-tbb-freethreading | loky | 9.42s | 5.89s (1.60x) | 3.52s (2.68x) | 2.46s (3.84x) | 2.05s (4.59x) | 2.08s (4.52x) | 2.54s (3.70x) | [2c9e0c85-32b6-4d1e-b199-f2fa6d9fa5f3](results/regression_pipeline_tuning/20261224T175825_2c9e0c85-32b6-4d1e-b199-f2fa6d9fa5f3.json) |
| mkl-tbb-freethreading | threading | 9.60s | 6.01s (1.60x) | 4.02s (2.39x) | 5.19s (1.85x) | 7.40s (1.30x) | 9.21s (1.04x) | 12.40s (0.77x) | [9a817418-2b35-4ce9-a86d-b31a3a2e34f5](results/regression_pipeline_tuning/20261224T175723_9a817418-2b35-4ce9-a86d-b31a3a2e34f5.json) |
| mkl-tbb-gil | loky | 7.23s | 4.46s (1.62x) | 2.75s (2.63x) | 1.95s (3.70x) | 1.64s (4.40x) | **1.55s (4.65x)** | 1.83s (3.94x) | [d56ed3a9-c85c-4124-8ded-cf76a291492e](results/regression_pipeline_tuning/20261224T175650_d56ed3a9-c85c-4124-8ded-cf76a291492e.json) |
| mkl-tbb-gil | threading | 7.30s | 6.74s (1.08x) | 7.76s (0.94x) | 9.09s (0.80x) | 9.93s (0.73x) | 9.56s (0.76x) | 8.73s (0.84x) | [83c40cfa-5f7e-474b-8606-79ec2064b89c](results/regression_pipeline_tuning/20261224T175544_83c40cfa-5f7e-474b-8606-79ec2064b89c.json) |
| openblas-openmp-freethreading | loky | 11.50s | 7.16s (1.61x) | 4.38s (2.63x) | 2.66s (4.32x) | 2.18s (5.27x) | 1.98s (5.82x) | 2.31s (4.98x) | [e25f86ff-e088-43a4-9976-d6f7dd9c7f75](results/regression_pipeline_tuning/20261224T175141_e25f86ff-e088-43a4-9976-d6f7dd9c7f75.json) |
| openblas-openmp-freethreading | threading | 11.76s | 7.50s (1.57x) | 4.84s (2.43x) | 5.21s (2.26x) | 7.27s (1.62x) | 8.92s (1.32x) | 10.80s (1.09x) | [9ba5ac32-1592-4946-b8af-4d34328c22bf](results/regression_pipeline_tuning/20261224T175036_9ba5ac32-1592-4946-b8af-4d34328c22bf.json) |
| openblas-openmp-gil | loky | 8.73s | 5.40s (1.61x) | 3.65s (2.39x) | 2.27s (3.84x) | 1.74s (5.03x) | **1.54s (5.68x)** | 1.68s (5.18x) | [ccd33ac0-5fe7-4f47-8148-1d7c92780dd3](results/regression_pipeline_tuning/20261224T175000_ccd33ac0-5fe7-4f47-8148-1d7c92780dd3.json) |
| openblas-openmp-gil | threading | 8.87s | 7.48s (1.19x) | 8.37s (1.06x) | 8.90s (1.00x) | 9.36s (0.95x) | 9.00s (0.99x) | 8.60s (1.03x) | [a622438d-1992-49d5-b5e0-cc42da1c2e5e](results/regression_pipeline_tuning/20261224T174853_a622438d-1992-49d5-b5e0-cc42da1c2e5e.json) |
| openblas-pthreads-freethreading | loky | 10.94s | 7.32s (1.49x) | 4.22s (2.59x) | 2.59s (4.22x) | 2.02s (5.41x) | 1.79s (6.12x) | 2.23s (4.90x) | [5ab03a1a-5064-44da-9406-d14c941960b0](results/regression_pipeline_tuning/20261224T174808_5ab03a1a-5064-44da-9406-d14c941960b0.json) |
| openblas-pthreads-freethreading | threading | 11.07s | 5.90s (1.88x) | 4.09s (2.71x) | 5.96s (1.86x) | 7.48s (1.48x) | 9.15s (1.21x) | 10.14s (1.09x) | [5da3d9fb-187c-45a7-a165-ddd42d92c82d](results/regression_pipeline_tuning/20261224T174706_5da3d9fb-187c-45a7-a165-ddd42d92c82d.json) |
| openblas-pthreads-gil | loky | 8.70s | 5.25s (1.66x) | 3.22s (2.70x) | 1.97s (4.43x) | 1.54s (5.66x) | **1.48s (5.90x)** | 1.72s (5.06x) | [a8c2ea32-a0d0-4433-a5ab-01c103562f04](results/regression_pipeline_tuning/20261224T174631_a8c2ea32-a0d0-4433-a5ab-01c103562f04.json) |
| openblas-pthreads-gil | threading | 8.78s | 7.43s (1.18x) | 7.65s (1.15x) | 8.79s (1.00x) | 10.31s (0.85x) | 9.29s (0.95x) | 8.52s (1.03x) | [48491af8-a2a7-46be-90c6-7bf4ce60b961](results/regression_pipeline_tuning/20261224T174523_48491af8-a2a7-46be-90c6-7bf4ce60b961.json) |
| pypi-freethreading | loky | 10.75s | 7.28s (1.48x) | 3.98s (2.70x) | 2.52s (4.26x) | 2.03s (5.29x) | 1.81s (5.93x) | 2.30s (4.68x) | [43e29cbb-ac83-4c51-8127-8891a649174e](results/regression_pipeline_tuning/20261224T174439_43e29cbb-ac83-4c51-8127-8891a649174e.json) |
| pypi-freethreading | threading | 10.82s | 6.08s (1.78x) | 3.69s (2.93x) | 5.50s (1.97x) | 7.78s (1.39x) | 11.67s (0.93x) | 14.44s (0.75x) | [c7c5f9d2-3bc0-4df4-8acb-5af71d2af7c3](results/regression_pipeline_tuning/20261224T174330_c7c5f9d2-3bc0-4df4-8acb-5af71d2af7c3.json) |
| pypi-gil | loky | 8.33s | 5.19s (1.61x) | 3.05s (2.74x) | 1.95s (4.28x) | 1.63s (5.12x) | **1.39s (6.01x)** | 1.69s (4.92x) | [181b0716-7084-4ffa-87a2-761b18094dba](results/regression_pipeline_tuning/20261224T174255_181b0716-7084-4ffa-87a2-761b18094dba.json) |
| pypi-gil | threading | 8.53s | 7.38s (1.15x) | 7.58s (1.12x) | 8.17s (1.04x) | 9.99s (0.85x) | 9.45s (0.90x) | 8.55s (1.00x) | [458514a2-1ffb-4352-bf95-23112965ef0d](results/regression_pipeline_tuning/20261224T174148_458514a2-1ffb-4352-bf95-23112965ef0d.json) |


</details>

## HistGradientBoostingRegressor pipeline (OpenMP-heavy)

Loaded 28 result file(s) from `results/hgb_pipeline_tuning`, kept 16 after deduplicating 12 older run(s) with the same hardware/setup.

### Apple M4 (arm64, 10 logical cores)

Runs: 8 total, 8 successful, 0 failed

<details>
<summary>Full results</summary>

#### All runs

| Pixi env | Joblib backend | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | Run |
| --- | --- | --- | --- | --- | --- | --- |
| openblas-pthreads-freethreading | loky | 81.50s | 60.20s (1.35x) | 44.93s (1.81x) | 37.52s (2.17x) | [f47beaa7-6301-4b8d-a4dd-ef2532e425dd](results/hgb_pipeline_tuning/20261224T163428_f47beaa7-6301-4b8d-a4dd-ef2532e425dd.json) |
| openblas-pthreads-freethreading | threading | 78.18s | 52.90s (1.48x) | 38.52s (2.03x) | **28.17s (2.78x)** | [34b9404a-555e-495d-98b3-9ddeb42deb62](results/hgb_pipeline_tuning/20261224T163102_34b9404a-555e-495d-98b3-9ddeb42deb62.json) |
| openblas-pthreads-gil | loky | 77.84s | 55.15s (1.41x) | 40.51s (1.92x) | 30.35s (2.56x) | [2862423e-e9f0-4686-9fd3-ff1f3883186d](results/hgb_pipeline_tuning/20261224T162718_2862423e-e9f0-4686-9fd3-ff1f3883186d.json) |
| openblas-pthreads-gil | threading | 76.59s | 60.12s (1.27x) | 49.91s (1.53x) | 43.86s (1.75x) | [5dc1ce2b-5939-4d98-a172-303d2c65d786](results/hgb_pipeline_tuning/20261224T162320_5dc1ce2b-5939-4d98-a172-303d2c65d786.json) |
| pypi-freethreading | loky | 81.04s | 55.00s (1.47x) | 39.59s (2.05x) | 32.43s (2.50x) | [240aafc7-6ff4-43a9-b76f-c9307d084dd5](results/hgb_pipeline_tuning/20261224T161933_240aafc7-6ff4-43a9-b76f-c9307d084dd5.json) |
| pypi-freethreading | threading | 76.93s | 47.83s (1.61x) | 37.73s (2.04x) | **30.09s (2.56x)** | [1510ba5e-57ab-4123-bd20-6cdb6dc47d09](results/hgb_pipeline_tuning/20261224T161612_1510ba5e-57ab-4123-bd20-6cdb6dc47d09.json) |
| pypi-gil | loky | 76.56s | 52.78s (1.45x) | 38.69s (1.98x) | 32.26s (2.37x) | [883a4bc9-e0b7-4254-a989-3b1e9ca941e0](results/hgb_pipeline_tuning/20261224T161234_883a4bc9-e0b7-4254-a989-3b1e9ca941e0.json) |
| pypi-gil | threading | 74.13s | 60.19s (1.23x) | 56.28s (1.32x) | 44.58s (1.66x) | [00b2bb12-c911-4565-a4b5-9589c013349f](results/hgb_pipeline_tuning/20261224T160831_00b2bb12-c911-4565-a4b5-9589c013349f.json) |


</details>

### Intel(R) Xeon(R) 6975P-C (x86_64, 64 logical cores)

Runs: 8 total, 8 successful, 0 failed

<details>
<summary>Full results</summary>

#### All runs

| Pixi env | Joblib backend | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| openblas-pthreads-freethreading | loky | 68.67s | 37.60s (1.83x) | 22.41s (3.06x) | 14.45s (4.75x) | 11.25s (6.10x) | 10.92s (6.29x) | 11.47s (5.99x) | [486ce2b8-c535-480e-a4e5-4748d5e3867f](results/hgb_pipeline_tuning/20261224T182716_486ce2b8-c535-480e-a4e5-4748d5e3867f.json) |
| openblas-pthreads-freethreading | threading | 68.19s | 36.93s (1.85x) | 20.94s (3.26x) | 14.26s (4.78x) | 11.51s (5.92x) | 13.01s (5.24x) | 13.91s (4.90x) | [d629688f-8a0c-4df5-87c9-8eb41057b567](results/hgb_pipeline_tuning/20261224T182403_d629688f-8a0c-4df5-87c9-8eb41057b567.json) |
| openblas-pthreads-gil | loky | 53.30s | 29.32s (1.82x) | 16.61s (3.21x) | 11.33s (4.70x) | **8.76s (6.08x)** | 8.78s (6.07x) | 9.28s (5.74x) | [cb056f59-caf5-4297-9728-5863408185e8](results/hgb_pipeline_tuning/20261224T182128_cb056f59-caf5-4297-9728-5863408185e8.json) |
| openblas-pthreads-gil | threading | 53.25s | 46.50s (1.14x) | 46.82s (1.14x) | 52.77s (1.01x) | 55.75s (0.96x) | 61.86s (0.86x) | 63.99s (0.83x) | [67417f0b-47f4-4223-bc45-b8ab162636ec](results/hgb_pipeline_tuning/20261224T181456_67417f0b-47f4-4223-bc45-b8ab162636ec.json) |
| pypi-freethreading | loky | 67.51s | 37.53s (1.80x) | 20.94s (3.22x) | 14.19s (4.76x) | 11.31s (5.97x) | 10.79s (6.26x) | 11.36s (5.94x) | [f48cf314-f5d2-4558-b069-b0995d776976](results/hgb_pipeline_tuning/20261224T181142_f48cf314-f5d2-4558-b069-b0995d776976.json) |
| pypi-freethreading | threading | 67.83s | 36.36s (1.87x) | 20.77s (3.27x) | 13.93s (4.87x) | 11.40s (5.95x) | 12.76s (5.32x) | 14.43s (4.70x) | [e4512cee-978f-4a92-9cc4-a18964e1678d](results/hgb_pipeline_tuning/20261224T180831_e4512cee-978f-4a92-9cc4-a18964e1678d.json) |
| pypi-gil | loky | 54.52s | 29.59s (1.84x) | 16.61s (3.28x) | 11.40s (4.78x) | 9.03s (6.04x) | **8.95s (6.09x)** | 9.47s (5.75x) | [ea60adbe-1e9c-472e-a900-7fc463b08512](results/hgb_pipeline_tuning/20261224T180554_ea60adbe-1e9c-472e-a900-7fc463b08512.json) |
| pypi-gil | threading | 54.40s | 46.24s (1.18x) | 47.28s (1.15x) | 51.96s (1.05x) | 55.49s (0.98x) | 61.86s (0.88x) | 65.02s (0.84x) | [60bcc2db-8af0-46ed-b483-af2a4f94acaf](results/hgb_pipeline_tuning/20261224T175920_60bcc2db-8af0-46ed-b483-af2a4f94acaf.json) |


</details>

