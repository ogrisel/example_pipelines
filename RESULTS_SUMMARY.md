# Pipeline tuning results

Speedups (in parentheses) are relative to `n_jobs=1`. The bold cell marks the single fastest absolute duration within each four-row GIL/free-threading × Joblib-backend group.

## Nystroem + RidgeCV pipeline (BLAS-heavy)

Loaded 36 result file(s) from `results/regression_pipeline_tuning`.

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
| mkl-freethreading | loky | 7.71s | 4.68s (1.65x) | 2.83s (2.72x) | 1.99s (3.86x) | 1.60s (4.80x) | 1.54s (5.00x) | 2.01s (3.83x) | [2b3c4c6d-433d-4636-941c-1bddfb4bd7e9](results/regression_pipeline_tuning/20261224T135946_2b3c4c6d-433d-4636-941c-1bddfb4bd7e9.json) |
| mkl-freethreading | threading | 7.68s | 4.93s (1.56x) | 3.25s (2.36x) | 4.98s (1.54x) | 6.56s (1.17x) | interrupted | interrupted | [fca0d473-8f6c-42a8-a8fd-f61d865a1c13](results/regression_pipeline_tuning/20261224T135849_fca0d473-8f6c-42a8-a8fd-f61d865a1c13.json) |
| mkl-gil | loky | 6.83s | 4.19s (1.63x) | 2.60s (2.63x) | 1.77s (3.86x) | 1.40s (4.89x) | **1.34s (5.11x)** | 1.67s (4.09x) | [577acb6d-92bc-4c9f-b53a-cfeb492dadda](results/regression_pipeline_tuning/20261224T135819_577acb6d-92bc-4c9f-b53a-cfeb492dadda.json) |
| mkl-gil | threading | 6.86s | 6.43s (1.07x) | 7.41s (0.93x) | 9.28s (0.74x) | 9.94s (0.69x) | 10.27s (0.67x) | 8.56s (0.80x) | [c90ef7b6-8541-476a-976e-7addd754e437](results/regression_pipeline_tuning/20261224T135713_c90ef7b6-8541-476a-976e-7addd754e437.json) |
| mkl-tbb-freethreading | loky | 7.96s | 5.00s (1.59x) | 3.09s (2.58x) | 2.21s (3.61x) | 1.83s (4.35x) | 1.94s (4.10x) | 2.22s (3.58x) | [90ac5037-1082-4383-8482-1b1a1f28c06c](results/regression_pipeline_tuning/20261224T140259_90ac5037-1082-4383-8482-1b1a1f28c06c.json) |
| mkl-tbb-freethreading | threading | 8.08s | 5.26s (1.53x) | 3.59s (2.25x) | 5.24s (1.54x) | 6.80s (1.19x) | interrupted | interrupted | [0df2d6b4-6138-4ad2-8bbd-ede3164e1cb8](results/regression_pipeline_tuning/20261224T140159_0df2d6b4-6138-4ad2-8bbd-ede3164e1cb8.json) |
| mkl-tbb-gil | loky | 7.25s | 4.48s (1.62x) | 2.73s (2.65x) | 1.94s (3.73x) | 1.58s (4.58x) | **1.57s (4.61x)** | 1.88s (3.85x) | [b2fda5d6-cff2-4727-8861-54930f3d2a09](results/regression_pipeline_tuning/20261224T140126_b2fda5d6-cff2-4727-8861-54930f3d2a09.json) |
| mkl-tbb-gil | threading | 7.29s | 6.76s (1.08x) | 7.67s (0.95x) | 9.17s (0.80x) | 10.08s (0.72x) | 9.58s (0.76x) | 8.95s (0.81x) | [35358399-0355-4ef5-8904-3e647d868c22](results/regression_pipeline_tuning/20261224T140020_35358399-0355-4ef5-8904-3e647d868c22.json) |
| openblas-openmp-freethreading | loky | 9.90s | 6.09s (1.63x) | 3.62s (2.73x) | 2.55s (3.88x) | 1.93s (5.12x) | 1.73s (5.72x) | 2.05s (4.82x) | [72affdf2-8b5b-47ad-96fe-8f523fb6af77](results/regression_pipeline_tuning/20261224T135633_72affdf2-8b5b-47ad-96fe-8f523fb6af77.json) |
| openblas-openmp-freethreading | threading | 9.86s | 6.58s (1.50x) | 4.37s (2.26x) | 4.74s (2.08x) | 6.57s (1.50x) | interrupted | interrupted | [b7c8e639-3cac-431d-92ff-c083132144f3](results/regression_pipeline_tuning/20261224T135524_b7c8e639-3cac-431d-92ff-c083132144f3.json) |
| openblas-openmp-gil | loky | 8.78s | 5.44s (1.61x) | 3.22s (2.72x) | 2.13s (4.11x) | 1.76s (4.98x) | **1.54s (5.69x)** | 1.74s (5.05x) | [a2720310-b278-4e73-9ae6-598be4fce326](results/regression_pipeline_tuning/20261224T135449_a2720310-b278-4e73-9ae6-598be4fce326.json) |
| openblas-openmp-gil | threading | 8.81s | 9.28s (0.95x) | 8.47s (1.04x) | 8.67s (1.02x) | 9.26s (0.95x) | 9.20s (0.96x) | 8.65s (1.02x) | [f726d76f-f9e8-4a28-9303-0041491b9c7c](results/regression_pipeline_tuning/20261224T135340_f726d76f-f9e8-4a28-9303-0041491b9c7c.json) |
| openblas-pthreads-freethreading | loky | 10.23s | 5.94s (1.72x) | 3.60s (2.84x) | 2.20s (4.64x) | 1.76s (5.81x) | 1.62s (6.33x) | 1.98s (5.16x) | [a669f69f-0480-4f30-ada4-d8b7e0e93597](results/regression_pipeline_tuning/20261224T135301_a669f69f-0480-4f30-ada4-d8b7e0e93597.json) |
| openblas-pthreads-freethreading | threading | 9.66s | 5.44s (1.78x) | 3.56s (2.72x) | 5.62s (1.72x) | 6.85s (1.41x) | interrupted | interrupted | [4fdd2b10-fbff-4ad2-b366-0b7d17c04161](results/regression_pipeline_tuning/20261224T135153_4fdd2b10-fbff-4ad2-b366-0b7d17c04161.json) |
| openblas-pthreads-gil | loky | 8.94s | 5.15s (1.74x) | 2.96s (3.02x) | 2.11s (4.25x) | 1.59s (5.63x) | **1.49s (6.02x)** | 1.70s (5.27x) | [b92ad885-681f-4583-a4e8-cd8e8e98050b](results/regression_pipeline_tuning/20261224T135119_b92ad885-681f-4583-a4e8-cd8e8e98050b.json) |
| openblas-pthreads-gil | threading | 8.60s | 7.29s (1.18x) | 7.62s (1.13x) | 8.85s (0.97x) | 9.93s (0.87x) | 9.05s (0.95x) | 8.61s (1.00x) | [72e577a6-0eb7-44dd-87da-ba067f06ac71](results/regression_pipeline_tuning/20261224T135012_72e577a6-0eb7-44dd-87da-ba067f06ac71.json) |
| pypi-freethreading | loky | 9.85s | 6.00s (1.64x) | 3.39s (2.91x) | 2.27s (4.33x) | 1.72s (5.72x) | 1.61s (6.13x) | 1.99s (4.94x) | [21af39b0-2438-4ff7-906d-6d04bcc3eeb1](results/regression_pipeline_tuning/20261224T134933_21af39b0-2438-4ff7-906d-6d04bcc3eeb1.json) |
| pypi-freethreading | threading | 9.89s | 5.35s (1.85x) | 3.37s (2.93x) | 5.16s (1.92x) | 6.80s (1.45x) | interrupted | interrupted | [1d98161b-439f-430f-9b92-8fb296f2bf42](results/regression_pipeline_tuning/20261224T134826_1d98161b-439f-430f-9b92-8fb296f2bf42.json) |
| pypi-gil | loky | 8.32s | 4.98s (1.67x) | 3.20s (2.60x) | 2.00s (4.16x) | 1.51s (5.49x) | **1.51s (5.52x)** | 1.67s (4.99x) | [a0a2c704-dc78-4696-a06f-d67d3c60057e](results/regression_pipeline_tuning/20261224T134752_a0a2c704-dc78-4696-a06f-d67d3c60057e.json) |
| pypi-gil | threading | 8.53s | 7.37s (1.16x) | 7.65s (1.11x) | 8.77s (0.97x) | 11.61s (0.73x) | 9.16s (0.93x) | 8.58s (0.99x) | [c1c6c5b4-59ca-49bc-9cea-d1a6668827c1](results/regression_pipeline_tuning/20261224T134643_c1c6c5b4-59ca-49bc-9cea-d1a6668827c1.json) |


</details>

## HistGradientBoostingRegressor pipeline (OpenMP-heavy)

Loaded 16 result file(s) from `results/hgb_pipeline_tuning`.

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
| openblas-pthreads-freethreading | loky | 55.57s | 31.17s (1.78x) | 17.40s (3.19x) | 12.26s (4.53x) | 9.64s (5.76x) | 9.93s (5.60x) | 10.61s (5.24x) | [261487b8-03e7-4dfe-adf7-820cc75178a7](results/hgb_pipeline_tuning/20261224T143341_261487b8-03e7-4dfe-adf7-820cc75178a7.json) |
| openblas-pthreads-freethreading | threading | 55.45s | 30.67s (1.81x) | 17.70s (3.13x) | 11.93s (4.65x) | 10.46s (5.30x) | 39.48s (1.40x) | interrupted | [aee623fb-bb66-4c43-a41f-df0115c0df95](results/hgb_pipeline_tuning/20261224T142920_aee623fb-bb66-4c43-a41f-df0115c0df95.json) |
| openblas-pthreads-gil | loky | 53.37s | 29.51s (1.81x) | 16.63s (3.21x) | 11.39s (4.69x) | 9.01s (5.92x) | **9.01s (5.93x)** | 9.28s (5.75x) | [86d2eaac-dd00-401a-af9f-cff3f1f9d72d](results/hgb_pipeline_tuning/20261224T142646_86d2eaac-dd00-401a-af9f-cff3f1f9d72d.json) |
| openblas-pthreads-gil | threading | 52.96s | 46.71s (1.13x) | 47.90s (1.11x) | 52.09s (1.02x) | 55.79s (0.95x) | 62.21s (0.85x) | 63.88s (0.83x) | [4596af22-3c01-4b91-ad6a-3220d8fe5b67](results/hgb_pipeline_tuning/20261224T142013_4596af22-3c01-4b91-ad6a-3220d8fe5b67.json) |
| pypi-freethreading | loky | 56.07s | 31.12s (1.80x) | 17.73s (3.16x) | 12.21s (4.59x) | 9.80s (5.72x) | 9.58s (5.85x) | 10.55s (5.32x) | [c6e94acf-8a8f-4792-8a6b-17775cd02644](results/hgb_pipeline_tuning/20261224T141729_c6e94acf-8a8f-4792-8a6b-17775cd02644.json) |
| pypi-freethreading | threading | 55.50s | 31.01s (1.79x) | 17.74s (3.13x) | 12.22s (4.54x) | 10.36s (5.35x) | 36.49s (1.52x) | interrupted | [73662797-621c-44e0-b14e-0c50cf30de3f](results/hgb_pipeline_tuning/20261224T141310_73662797-621c-44e0-b14e-0c50cf30de3f.json) |
| pypi-gil | loky | 54.64s | 29.77s (1.84x) | 16.74s (3.26x) | 11.43s (4.78x) | **8.97s (6.09x)** | 9.18s (5.95x) | 9.49s (5.75x) | [de4f773c-e5ea-4348-bdfb-e54f6c92e7ce](results/hgb_pipeline_tuning/20261224T141034_de4f773c-e5ea-4348-bdfb-e54f6c92e7ce.json) |
| pypi-gil | threading | 53.75s | 46.68s (1.15x) | 46.87s (1.15x) | 52.20s (1.03x) | 56.01s (0.96x) | 63.94s (0.84x) | 67.46s (0.80x) | [ea920c2f-7019-4ba4-bab0-adb37b2347d2](results/hgb_pipeline_tuning/20261224T140356_ea920c2f-7019-4ba4-bab0-adb37b2347d2.json) |


</details>

