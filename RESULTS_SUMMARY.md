# Pipeline tuning results

## Nystroem + RidgeCV pipeline (BLAS-heavy)

Loaded 76 result file(s) from `results/regression_pipeline_tuning`, kept 52 after deduplicating 24 older run(s) with the same hardware/setup.

### Apple M4 (arm64, 10 logical cores)

Runs: 16 total, 16 successful, 0 failed

#### Most efficient (absolute speed)

| Rank | GIL | Distribution | Joblib backend | BLAS | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=10` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | Accelerate | 5.48s | 3.13s (1.75x) | 2.22s (2.47x) | n/a | 1.83s (2.99x) | [25a60178-1f56-43c7-b541-67a6d334d710](results/regression_pipeline_tuning/20261021T102328_25a60178-1f56-43c7-b541-67a6d334d710.json) |
| #2 | no-gil | conda-forge | threading | OpenBLAS (VORTEX, openmp) | 7.24s | 4.32s (1.68x) | 4.10s (1.76x) | n/a | 2.34s (3.09x) | [99d97bcf-92ac-4262-8cb9-6c54272683e1](results/regression_pipeline_tuning/20261021T102136_99d97bcf-92ac-4262-8cb9-6c54272683e1.json) |
| #3 | no-gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 14.53s | 7.65s (1.90x) | 4.46s (3.26x) | n/a | 2.55s (5.70x) | [638a1899-8dd9-4a78-b2d9-ac3b69038961](results/regression_pipeline_tuning/20261021T102237_638a1899-8dd9-4a78-b2d9-ac3b69038961.json) |

#### Slowest (absolute duration at any n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Duration | Run |
| --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 41.15s @ n_jobs=8 | [bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5](results/regression_pipeline_tuning/20260630T163317_bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5.json) |
| #2 | gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 30.87s @ n_jobs=2 | [bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5](results/regression_pipeline_tuning/20260630T163317_bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5.json) |
| #3 | gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 28.15s @ n_jobs=4 | [bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5](results/regression_pipeline_tuning/20260630T163317_bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5.json) |

#### Best scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Speedup | Parallel efficiency | Duration | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=10` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 5.70x | 0.57 | 2.55s @ n_jobs=10 | 14.53s | 7.65s (1.90x) | 4.46s (3.26x) | n/a | 2.55s (5.70x) | [638a1899-8dd9-4a78-b2d9-ac3b69038961](results/regression_pipeline_tuning/20261021T102237_638a1899-8dd9-4a78-b2d9-ac3b69038961.json) |
| #2 | no-gil | conda-forge | loky | OpenBLAS (VORTEX, pthreads) | 3.42x | 0.34 | 3.62s @ n_jobs=10 | 12.37s | 9.17s (1.35x) | 6.09s (2.03x) | n/a | 3.62s (3.42x) | [f2fa0952-7924-43d2-8824-bfbbb8850294](results/regression_pipeline_tuning/20261021T102203_f2fa0952-7924-43d2-8824-bfbbb8850294.json) |
| #3 | no-gil | conda-forge | threading | OpenBLAS (VORTEX, openmp) | 3.09x | 0.31 | 2.34s @ n_jobs=10 | 7.24s | 4.32s (1.68x) | 4.10s (1.76x) | n/a | 2.34s (3.09x) | [99d97bcf-92ac-4262-8cb9-6c54272683e1](results/regression_pipeline_tuning/20261021T102136_99d97bcf-92ac-4262-8cb9-6c54272683e1.json) |

#### Worst scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=10` | Peak speedup | Speedup @ max | Slowdown @ max | Max-core efficiency | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 22.93s | 30.87s (0.74x) | 28.15s (0.81x) | 41.15s (0.56x) | n/a | 1.00x (22.93s @ n_jobs=1) | 0.56x (41.15s @ n_jobs=8) | 1.79x | 0.07 | [bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5](results/regression_pipeline_tuning/20260630T163317_bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5.json) |
| #2 | no-gil | pypi | threading | Accelerate | 7.11s | 4.71s (1.51x) | 4.70s (1.51x) | 8.02s (0.89x) | n/a | 1.51x (4.70s @ n_jobs=4) | 0.89x (8.02s @ n_jobs=8) | 1.13x | 0.11 | [31c0ff23-f0ce-4da9-9470-f28f5e26cef5](results/regression_pipeline_tuning/20260630T163223_31c0ff23-f0ce-4da9-9470-f28f5e26cef5.json) |
| #3 | gil | pypi | threading | Accelerate | 6.57s | 6.08s (1.08x) | 6.53s (1.01x) | 6.98s (0.94x) | n/a | 1.08x (6.08s @ n_jobs=2) | 0.94x (6.98s @ n_jobs=8) | 1.06x | 0.12 | [5a3dda15-7e5e-4b77-a544-ea40d8eace95](results/regression_pipeline_tuning/20260630T163131_5a3dda15-7e5e-4b77-a544-ea40d8eace95.json) |

<details>
<summary>Full results and GIL vs free-threading comparisons</summary>

#### All runs

| GIL | Distribution | Joblib backend | BLAS | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=10` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no-gil | conda-forge | loky | Accelerate | 5.81s | 4.25s (1.37x) | 2.96s (1.96x) | n/a | 3.06s (1.90x) | [e32c2cb1-103a-4009-95b4-b46dffe16e08](results/regression_pipeline_tuning/20261021T102309_e32c2cb1-103a-4009-95b4-b46dffe16e08.json) |
| no-gil | conda-forge | threading | Accelerate | 5.48s | 3.13s (1.75x) | 2.22s (2.47x) | n/a | 1.83s (2.99x) | [25a60178-1f56-43c7-b541-67a6d334d710](results/regression_pipeline_tuning/20261021T102328_25a60178-1f56-43c7-b541-67a6d334d710.json) |
| gil | conda-forge | loky | Accelerate | 7.52s | 6.64s (1.13x) | 5.44s (1.38x) | 5.13s (1.47x) | n/a | [2564caea-bde7-40b2-a705-1e18e9733fe7](results/regression_pipeline_tuning/20260630T164221_2564caea-bde7-40b2-a705-1e18e9733fe7.json) |
| gil | conda-forge | threading | Accelerate | 7.72s | 7.29s (1.06x) | 7.80s (0.99x) | 7.94s (0.97x) | n/a | [335b67a5-cac7-4726-bb3b-b37953c367af](results/regression_pipeline_tuning/20260630T164149_335b67a5-cac7-4726-bb3b-b37953c367af.json) |
| no-gil | conda-forge | loky | OpenBLAS (VORTEX, openmp) | 7.39s | 6.30s (1.17x) | 5.07s (1.46x) | n/a | 3.56s (2.07x) | [36adebdc-55dd-46e9-ad81-11022de75a25](results/regression_pipeline_tuning/20261021T102111_36adebdc-55dd-46e9-ad81-11022de75a25.json) |
| no-gil | conda-forge | threading | OpenBLAS (VORTEX, openmp) | 7.24s | 4.32s (1.68x) | 4.10s (1.76x) | n/a | 2.34s (3.09x) | [99d97bcf-92ac-4262-8cb9-6c54272683e1](results/regression_pipeline_tuning/20261021T102136_99d97bcf-92ac-4262-8cb9-6c54272683e1.json) |
| gil | conda-forge | loky | OpenBLAS (VORTEX, openmp) | 12.22s | 9.39s (1.30x) | 7.90s (1.55x) | 8.23s (1.49x) | n/a | [a1893585-e4f9-4fed-b426-843588251b4e](results/regression_pipeline_tuning/20260630T163958_a1893585-e4f9-4fed-b426-843588251b4e.json) |
| gil | conda-forge | threading | OpenBLAS (VORTEX, openmp) | 11.72s | n/a | n/a | n/a | n/a | [f5e206a4-b8fc-43dc-89d6-1904aaa2c426](results/regression_pipeline_tuning/20260630T163943_f5e206a4-b8fc-43dc-89d6-1904aaa2c426.json) |
| no-gil | conda-forge | loky | OpenBLAS (VORTEX, pthreads) | 12.37s | 9.17s (1.35x) | 6.09s (2.03x) | n/a | 3.62s (3.42x) | [f2fa0952-7924-43d2-8824-bfbbb8850294](results/regression_pipeline_tuning/20261021T102203_f2fa0952-7924-43d2-8824-bfbbb8850294.json) |
| no-gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 14.53s | 7.65s (1.90x) | 4.46s (3.26x) | n/a | 2.55s (5.70x) | [638a1899-8dd9-4a78-b2d9-ac3b69038961](results/regression_pipeline_tuning/20261021T102237_638a1899-8dd9-4a78-b2d9-ac3b69038961.json) |
| gil | conda-forge | loky | OpenBLAS (VORTEX, pthreads) | 22.50s | 19.43s (1.16x) | 8.84s (2.55x) | 8.45s (2.66x) | n/a | [d0182909-5e43-47e5-a5cb-c256a113a847](results/regression_pipeline_tuning/20260630T163524_d0182909-5e43-47e5-a5cb-c256a113a847.json) |
| gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 22.93s | 30.87s (0.74x) | 28.15s (0.81x) | 41.15s (0.56x) | n/a | [bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5](results/regression_pipeline_tuning/20260630T163317_bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5.json) |
| no-gil | pypi | loky | Accelerate | 7.12s | 5.07s (1.41x) | 3.92s (1.82x) | 5.42s (1.32x) | n/a | [d43b8345-1dd3-4bb2-9037-45f9edcb8830](results/regression_pipeline_tuning/20260630T163248_d43b8345-1dd3-4bb2-9037-45f9edcb8830.json) |
| no-gil | pypi | threading | Accelerate | 7.11s | 4.71s (1.51x) | 4.70s (1.51x) | 8.02s (0.89x) | n/a | [31c0ff23-f0ce-4da9-9470-f28f5e26cef5](results/regression_pipeline_tuning/20260630T163223_31c0ff23-f0ce-4da9-9470-f28f5e26cef5.json) |
| gil | pypi | loky | Accelerate | 6.93s | 4.95s (1.40x) | 3.17s (2.19x) | 2.84s (2.44x) | n/a | [110c179e-51d2-4fc4-b5ac-e7bbd0583590](results/regression_pipeline_tuning/20260630T163158_110c179e-51d2-4fc4-b5ac-e7bbd0583590.json) |
| gil | pypi | threading | Accelerate | 6.57s | 6.08s (1.08x) | 6.53s (1.01x) | 6.98s (0.94x) | n/a | [5a3dda15-7e5e-4b77-a544-ea40d8eace95](results/regression_pipeline_tuning/20260630T163131_5a3dda15-7e5e-4b77-a544-ea40d8eace95.json) |

#### GIL vs free-threading comparisons

| Stack / backend | Metric | GIL | No-GIL | Verdict |
| --- | --- | --- | --- | --- |
| newaccelerate / loky | single-thread baseline | 7.52s | 5.81s | no-gil 1.29x faster |
| newaccelerate / loky | best duration | 5.13s @ n_jobs=8 | 2.96s @ n_jobs=4 | no-gil 1.73x faster |
| newaccelerate / loky | peak speedup | 1.47x (5.13s @ n_jobs=8) | 1.96x (2.96s @ n_jobs=4) | no-gil 1.34x better |
| newaccelerate / loky | speedup at max cores | 1.47x (5.13s @ n_jobs=8) | 1.90x (3.06s @ n_jobs=10) | no-gil 1.30x better |
| newaccelerate / threading | single-thread baseline | 7.72s | 5.48s | no-gil 1.41x faster |
| newaccelerate / threading | best duration | 7.29s @ n_jobs=2 | 1.83s @ n_jobs=10 | no-gil 3.98x faster |
| newaccelerate / threading | peak speedup | 1.06x (7.29s @ n_jobs=2) | 2.99x (1.83s @ n_jobs=10) | no-gil 2.83x better |
| newaccelerate / threading | speedup at max cores | 0.97x (7.94s @ n_jobs=8) | 2.99x (1.83s @ n_jobs=10) | no-gil 3.08x better |
| openblas-openmp / loky | single-thread baseline | 12.22s | 7.39s | no-gil 1.65x faster |
| openblas-openmp / loky | best duration | 7.90s @ n_jobs=4 | 3.56s @ n_jobs=10 | no-gil 2.22x faster |
| openblas-openmp / loky | peak speedup | 1.55x (7.90s @ n_jobs=4) | 2.07x (3.56s @ n_jobs=10) | no-gil 1.34x better |
| openblas-openmp / loky | speedup at max cores | 1.49x (8.23s @ n_jobs=8) | 2.07x (3.56s @ n_jobs=10) | no-gil 1.40x better |
| openblas-openmp / threading | single-thread baseline | 11.72s | 7.24s | no-gil 1.62x faster |
| openblas-openmp / threading | best duration | 11.72s @ n_jobs=1 | 2.34s @ n_jobs=10 | no-gil 5.01x faster |
| openblas-openmp / threading | peak speedup | 1.00x (11.72s @ n_jobs=1) | 3.09x (2.34s @ n_jobs=10) | no-gil 3.09x better |
| openblas-openmp / threading | speedup at max cores | 1.00x (11.72s @ n_jobs=1) | 3.09x (2.34s @ n_jobs=10) | no-gil 3.09x better |
| openblas-pthreads / loky | single-thread baseline | 22.50s | 12.37s | no-gil 1.82x faster |
| openblas-pthreads / loky | best duration | 8.45s @ n_jobs=8 | 3.62s @ n_jobs=10 | no-gil 2.34x faster |
| openblas-pthreads / loky | peak speedup | 2.66x (8.45s @ n_jobs=8) | 3.42x (3.62s @ n_jobs=10) | no-gil 1.28x better |
| openblas-pthreads / loky | speedup at max cores | 2.66x (8.45s @ n_jobs=8) | 3.42x (3.62s @ n_jobs=10) | no-gil 1.28x better |
| openblas-pthreads / threading | single-thread baseline | 22.93s | 14.53s | no-gil 1.58x faster |
| openblas-pthreads / threading | best duration | 22.93s @ n_jobs=1 | 2.55s @ n_jobs=10 | no-gil 8.99x faster |
| openblas-pthreads / threading | peak speedup | 1.00x (22.93s @ n_jobs=1) | 5.70x (2.55s @ n_jobs=10) | no-gil 5.70x better |
| openblas-pthreads / threading | speedup at max cores | 0.56x (41.15s @ n_jobs=8) | 5.70x (2.55s @ n_jobs=10) | no-gil 10.22x better |
| pypi / loky | single-thread baseline | 6.93s | 7.12s | gil 1.03x faster |
| pypi / loky | best duration | 2.84s @ n_jobs=8 | 3.92s @ n_jobs=4 | gil 1.38x faster |
| pypi / loky | peak speedup | 2.44x (2.84s @ n_jobs=8) | 1.82x (3.92s @ n_jobs=4) | gil 1.34x better |
| pypi / loky | speedup at max cores | 2.44x (2.84s @ n_jobs=8) | 1.32x (5.42s @ n_jobs=8) | gil 1.86x better |
| pypi / threading | single-thread baseline | 6.57s | 7.11s | gil 1.08x faster |
| pypi / threading | best duration | 6.08s @ n_jobs=2 | 4.70s @ n_jobs=4 | no-gil 1.29x faster |
| pypi / threading | peak speedup | 1.08x (6.08s @ n_jobs=2) | 1.51x (4.70s @ n_jobs=4) | no-gil 1.40x better |
| pypi / threading | speedup at max cores | 0.94x (6.98s @ n_jobs=8) | 0.89x (8.02s @ n_jobs=8) | gil 1.06x better |

##### Summary across paired stacks

| Metric | GIL wins | No-GIL wins |
| --- | --- | --- |
| single-thread baseline | 2 | 6 |
| best duration | 1 | 7 |
| peak speedup | 1 | 7 |
| speedup at max cores | 2 | 6 |


</details>

### Intel(R) Core(TM) Ultra X7 358H (x86_64, 16 logical cores)

Runs: 16 total, 16 successful, 0 failed

#### Most efficient (absolute speed)

| Rank | GIL | Distribution | Joblib backend | BLAS | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | loky | OpenBLAS (Haswell, openmp) | 8.25s | 4.90s (1.68x) | 2.80s (2.95x) | 2.05s (4.02x) | 1.76s (4.69x) | [7dafeda5-8947-4f73-b7b3-0f46aafeabe5](results/regression_pipeline_tuning/20260630T121737_7dafeda5-8947-4f73-b7b3-0f46aafeabe5.json) |
| #2 | gil | conda-forge | loky | MKL (intel) | 8.53s | 4.97s (1.72x) | 2.74s (3.11x) | 2.04s (4.19x) | 1.76s (4.83x) | [583d411c-8ccf-4e82-be79-806aedb756e9](results/regression_pipeline_tuning/20260630T122116_583d411c-8ccf-4e82-be79-806aedb756e9.json) |
| #3 | no-gil | conda-forge | loky | MKL (intel) | 10.32s | 6.57s (1.57x) | 3.56s (2.90x) | 2.45s (4.21x) | 2.10s (4.91x) | [dc92a4d4-3f1b-449f-b999-7aad18f7c8fc](results/regression_pipeline_tuning/20260630T122251_dc92a4d4-3f1b-449f-b999-7aad18f7c8fc.json) |

#### Slowest (absolute duration at any n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Duration | Run |
| --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | MKL (intel) | 32.96s @ n_jobs=16 | [7ae1d70f-b9d1-48d0-9a7b-87d432594d1c](results/regression_pipeline_tuning/20260630T122140_7ae1d70f-b9d1-48d0-9a7b-87d432594d1c.json) |
| #2 | no-gil | conda-forge | threading | OpenBLAS (Haswell, openmp) | 30.74s @ n_jobs=16 | [5fffc163-ee00-4640-9d26-b89ab729c80f](results/regression_pipeline_tuning/20260630T121801_5fffc163-ee00-4640-9d26-b89ab729c80f.json) |
| #3 | gil | conda-forge | threading | OpenBLAS (Haswell, openmp) | 25.86s @ n_jobs=16 | [d9b19d91-1ab2-4c9f-a66d-f1502276d58e](results/regression_pipeline_tuning/20260630T121618_d9b19d91-1ab2-4c9f-a66d-f1502276d58e.json) |

#### Best scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Speedup | Parallel efficiency | Duration | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | loky | MKL (intel) | 4.91x | 0.31 | 2.10s @ n_jobs=16 | 10.32s | 6.57s (1.57x) | 3.56s (2.90x) | 2.45s (4.21x) | 2.10s (4.91x) | [dc92a4d4-3f1b-449f-b999-7aad18f7c8fc](results/regression_pipeline_tuning/20260630T122251_dc92a4d4-3f1b-449f-b999-7aad18f7c8fc.json) |
| #2 | gil | conda-forge | loky | MKL (intel) | 4.83x | 0.30 | 1.76s @ n_jobs=16 | 8.53s | 4.97s (1.72x) | 2.74s (3.11x) | 2.04s (4.19x) | 1.76s (4.83x) | [583d411c-8ccf-4e82-be79-806aedb756e9](results/regression_pipeline_tuning/20260630T122116_583d411c-8ccf-4e82-be79-806aedb756e9.json) |
| #3 | gil | conda-forge | loky | OpenBLAS (Haswell, openmp) | 4.69x | 0.29 | 1.76s @ n_jobs=16 | 8.25s | 4.90s (1.68x) | 2.80s (2.95x) | 2.05s (4.02x) | 1.76s (4.69x) | [7dafeda5-8947-4f73-b7b3-0f46aafeabe5](results/regression_pipeline_tuning/20260630T121737_7dafeda5-8947-4f73-b7b3-0f46aafeabe5.json) |

#### Worst scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | Peak speedup | Speedup @ max | Slowdown @ max | Max-core efficiency | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | MKL (intel) | 10.42s | 7.87s (1.32x) | 6.54s (1.59x) | 11.80s (0.88x) | 32.96s (0.32x) | 1.59x (6.54s @ n_jobs=4) | 0.32x (32.96s @ n_jobs=16) | 3.16x | 0.02 | [7ae1d70f-b9d1-48d0-9a7b-87d432594d1c](results/regression_pipeline_tuning/20260630T122140_7ae1d70f-b9d1-48d0-9a7b-87d432594d1c.json) |
| #2 | gil | conda-forge | threading | OpenBLAS (Haswell, openmp) | 8.26s | 9.22s (0.90x) | 13.48s (0.61x) | 20.97s (0.39x) | 25.86s (0.32x) | 1.00x (8.26s @ n_jobs=1) | 0.32x (25.86s @ n_jobs=16) | 3.13x | 0.02 | [d9b19d91-1ab2-4c9f-a66d-f1502276d58e](results/regression_pipeline_tuning/20260630T121618_d9b19d91-1ab2-4c9f-a66d-f1502276d58e.json) |
| #3 | no-gil | conda-forge | threading | OpenBLAS (Haswell, openmp) | 10.30s | 8.24s (1.25x) | 8.75s (1.18x) | 20.48s (0.50x) | 30.74s (0.34x) | 1.25x (8.24s @ n_jobs=2) | 0.34x (30.74s @ n_jobs=16) | 2.98x | 0.02 | [5fffc163-ee00-4640-9d26-b89ab729c80f](results/regression_pipeline_tuning/20260630T121801_5fffc163-ee00-4640-9d26-b89ab729c80f.json) |

<details>
<summary>Full results and GIL vs free-threading comparisons</summary>

#### All runs

| GIL | Distribution | Joblib backend | BLAS | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no-gil | conda-forge | loky | MKL (intel) | 10.32s | 6.57s (1.57x) | 3.56s (2.90x) | 2.45s (4.21x) | 2.10s (4.91x) | [dc92a4d4-3f1b-449f-b999-7aad18f7c8fc](results/regression_pipeline_tuning/20260630T122251_dc92a4d4-3f1b-449f-b999-7aad18f7c8fc.json) |
| no-gil | conda-forge | threading | MKL (intel) | 10.42s | 7.87s (1.32x) | 6.54s (1.59x) | 11.80s (0.88x) | 32.96s (0.32x) | [7ae1d70f-b9d1-48d0-9a7b-87d432594d1c](results/regression_pipeline_tuning/20260630T122140_7ae1d70f-b9d1-48d0-9a7b-87d432594d1c.json) |
| gil | conda-forge | loky | MKL (intel) | 8.53s | 4.97s (1.72x) | 2.74s (3.11x) | 2.04s (4.19x) | 1.76s (4.83x) | [583d411c-8ccf-4e82-be79-806aedb756e9](results/regression_pipeline_tuning/20260630T122116_583d411c-8ccf-4e82-be79-806aedb756e9.json) |
| gil | conda-forge | threading | MKL (intel) | 8.71s | 10.42s (0.84x) | 16.92s (0.51x) | 23.17s (0.38x) | 24.77s (0.35x) | [4e3e99f8-36e2-4edd-8f3c-8fa9c6dd1a0d](results/regression_pipeline_tuning/20260630T121951_4e3e99f8-36e2-4edd-8f3c-8fa9c6dd1a0d.json) |
| no-gil | conda-forge | loky | OpenBLAS (Haswell, openmp) | 10.18s | 6.52s (1.56x) | 3.57s (2.85x) | 2.74s (3.72x) | 3.39s (3.01x) | [d353ceb2-b6ff-496d-bbb5-1ca0fc9f1639](results/regression_pipeline_tuning/20260630T121920_d353ceb2-b6ff-496d-bbb5-1ca0fc9f1639.json) |
| no-gil | conda-forge | threading | OpenBLAS (Haswell, openmp) | 10.30s | 8.24s (1.25x) | 8.75s (1.18x) | 20.48s (0.50x) | 30.74s (0.34x) | [5fffc163-ee00-4640-9d26-b89ab729c80f](results/regression_pipeline_tuning/20260630T121801_5fffc163-ee00-4640-9d26-b89ab729c80f.json) |
| gil | conda-forge | loky | OpenBLAS (Haswell, openmp) | 8.25s | 4.90s (1.68x) | 2.80s (2.95x) | 2.05s (4.02x) | 1.76s (4.69x) | [7dafeda5-8947-4f73-b7b3-0f46aafeabe5](results/regression_pipeline_tuning/20260630T121737_7dafeda5-8947-4f73-b7b3-0f46aafeabe5.json) |
| gil | conda-forge | threading | OpenBLAS (Haswell, openmp) | 8.26s | 9.22s (0.90x) | 13.48s (0.61x) | 20.97s (0.39x) | 25.86s (0.32x) | [d9b19d91-1ab2-4c9f-a66d-f1502276d58e](results/regression_pipeline_tuning/20260630T121618_d9b19d91-1ab2-4c9f-a66d-f1502276d58e.json) |
| no-gil | conda-forge | loky | OpenBLAS (Haswell, pthreads) | 12.29s | 8.66s (1.42x) | 5.42s (2.27x) | 3.76s (3.27x) | 3.27s (3.76x) | [5bcea684-297c-4924-88cf-f032efe74b87](results/regression_pipeline_tuning/20260630T121540_5bcea684-297c-4924-88cf-f032efe74b87.json) |
| no-gil | conda-forge | threading | OpenBLAS (Haswell, pthreads) | 12.19s | 13.73s (0.89x) | 14.97s (0.81x) | 16.84s (0.72x) | 22.24s (0.55x) | [0c0bf7a7-b8ca-4feb-9050-fe8af0363464](results/regression_pipeline_tuning/20260630T121418_0c0bf7a7-b8ca-4feb-9050-fe8af0363464.json) |
| gil | conda-forge | loky | OpenBLAS (Haswell, pthreads) | 10.57s | 7.09s (1.49x) | 4.40s (2.40x) | 3.14s (3.36x) | 2.85s (3.71x) | [888ff5a2-cecd-492b-bc39-61d1969ed2c3](results/regression_pipeline_tuning/20260630T121345_888ff5a2-cecd-492b-bc39-61d1969ed2c3.json) |
| gil | conda-forge | threading | OpenBLAS (Haswell, pthreads) | 10.34s | 12.16s (0.85x) | 15.13s (0.68x) | 14.76s (0.70x) | 15.68s (0.66x) | [fcfa8ee5-cacb-4f57-ac7c-77936d89267a](results/regression_pipeline_tuning/20260630T121237_fcfa8ee5-cacb-4f57-ac7c-77936d89267a.json) |
| no-gil | pypi | loky | OpenBLAS (Haswell, pthreads) | 12.26s | 8.66s (1.42x) | 5.32s (2.30x) | 3.68s (3.33x) | 3.20s (3.84x) | [73ece25f-309b-4bed-a825-715ff20d2c73](results/regression_pipeline_tuning/20260630T121158_73ece25f-309b-4bed-a825-715ff20d2c73.json) |
| no-gil | pypi | threading | OpenBLAS (Haswell, pthreads) | 11.31s | 12.70s (0.89x) | 12.98s (0.87x) | 16.36s (0.69x) | 20.94s (0.54x) | [88cb30e8-bf45-4b01-b3e0-02ea55c05cee](results/regression_pipeline_tuning/20260630T121043_88cb30e8-bf45-4b01-b3e0-02ea55c05cee.json) |
| gil | pypi | loky | OpenBLAS (Haswell, pthreads) | 10.34s | 7.22s (1.43x) | 4.04s (2.56x) | 2.74s (3.78x) | 2.42s (4.27x) | [fa2454ef-cd46-4d37-996e-3b0cd4efc760](results/regression_pipeline_tuning/20260630T121011_fa2454ef-cd46-4d37-996e-3b0cd4efc760.json) |
| gil | pypi | threading | OpenBLAS (Haswell, pthreads) | 7.81s | 7.98s (0.98x) | 11.26s (0.69x) | 11.78s (0.66x) | 14.01s (0.56x) | [5f771075-b4b8-44a1-8d3b-9528d940fce2](results/regression_pipeline_tuning/20260630T120917_5f771075-b4b8-44a1-8d3b-9528d940fce2.json) |

#### GIL vs free-threading comparisons

| Stack / backend | Metric | GIL | No-GIL | Verdict |
| --- | --- | --- | --- | --- |
| mkl / loky | single-thread baseline | 8.53s | 10.32s | gil 1.21x faster |
| mkl / loky | best duration | 1.76s @ n_jobs=16 | 2.10s @ n_jobs=16 | gil 1.19x faster |
| mkl / loky | peak speedup | 4.83x (1.76s @ n_jobs=16) | 4.91x (2.10s @ n_jobs=16) | no-gil 1.02x better |
| mkl / loky | speedup at max cores | 4.83x (1.76s @ n_jobs=16) | 4.91x (2.10s @ n_jobs=16) | no-gil 1.02x better |
| mkl / threading | single-thread baseline | 8.71s | 10.42s | gil 1.20x faster |
| mkl / threading | best duration | 8.71s @ n_jobs=1 | 6.54s @ n_jobs=4 | no-gil 1.33x faster |
| mkl / threading | peak speedup | 1.00x (8.71s @ n_jobs=1) | 1.59x (6.54s @ n_jobs=4) | no-gil 1.59x better |
| mkl / threading | speedup at max cores | 0.35x (24.77s @ n_jobs=16) | 0.32x (32.96s @ n_jobs=16) | gil 1.11x better |
| openblas-openmp / loky | single-thread baseline | 8.25s | 10.18s | gil 1.23x faster |
| openblas-openmp / loky | best duration | 1.76s @ n_jobs=16 | 2.74s @ n_jobs=8 | gil 1.56x faster |
| openblas-openmp / loky | peak speedup | 4.69x (1.76s @ n_jobs=16) | 3.72x (2.74s @ n_jobs=8) | gil 1.26x better |
| openblas-openmp / loky | speedup at max cores | 4.69x (1.76s @ n_jobs=16) | 3.01x (3.39s @ n_jobs=16) | gil 1.56x better |
| openblas-openmp / threading | single-thread baseline | 8.26s | 10.30s | gil 1.25x faster |
| openblas-openmp / threading | best duration | 8.26s @ n_jobs=1 | 8.24s @ n_jobs=2 | no-gil 1.00x faster |
| openblas-openmp / threading | peak speedup | 1.00x (8.26s @ n_jobs=1) | 1.25x (8.24s @ n_jobs=2) | no-gil 1.25x better |
| openblas-openmp / threading | speedup at max cores | 0.32x (25.86s @ n_jobs=16) | 0.34x (30.74s @ n_jobs=16) | no-gil 1.05x better |
| openblas-pthreads / loky | single-thread baseline | 10.57s | 12.29s | gil 1.16x faster |
| openblas-pthreads / loky | best duration | 2.85s @ n_jobs=16 | 3.27s @ n_jobs=16 | gil 1.15x faster |
| openblas-pthreads / loky | peak speedup | 3.71x (2.85s @ n_jobs=16) | 3.76x (3.27s @ n_jobs=16) | no-gil 1.01x better |
| openblas-pthreads / loky | speedup at max cores | 3.71x (2.85s @ n_jobs=16) | 3.76x (3.27s @ n_jobs=16) | no-gil 1.01x better |
| openblas-pthreads / threading | single-thread baseline | 10.34s | 12.19s | gil 1.18x faster |
| openblas-pthreads / threading | best duration | 10.34s @ n_jobs=1 | 12.19s @ n_jobs=1 | gil 1.18x faster |
| openblas-pthreads / threading | peak speedup | 1.00x (10.34s @ n_jobs=1) | 1.00x (12.19s @ n_jobs=1) | tie |
| openblas-pthreads / threading | speedup at max cores | 0.66x (15.68s @ n_jobs=16) | 0.55x (22.24s @ n_jobs=16) | gil 1.20x better |
| pypi / loky | single-thread baseline | 10.34s | 12.26s | gil 1.19x faster |
| pypi / loky | best duration | 2.42s @ n_jobs=16 | 3.20s @ n_jobs=16 | gil 1.32x faster |
| pypi / loky | peak speedup | 4.27x (2.42s @ n_jobs=16) | 3.84x (3.20s @ n_jobs=16) | gil 1.11x better |
| pypi / loky | speedup at max cores | 4.27x (2.42s @ n_jobs=16) | 3.84x (3.20s @ n_jobs=16) | gil 1.11x better |
| pypi / threading | single-thread baseline | 7.81s | 11.31s | gil 1.45x faster |
| pypi / threading | best duration | 7.81s @ n_jobs=1 | 11.31s @ n_jobs=1 | gil 1.45x faster |
| pypi / threading | peak speedup | 1.00x (7.81s @ n_jobs=1) | 1.00x (11.31s @ n_jobs=1) | tie |
| pypi / threading | speedup at max cores | 0.56x (14.01s @ n_jobs=16) | 0.54x (20.94s @ n_jobs=16) | gil 1.03x better |

##### Summary across paired stacks

| Metric | GIL wins | No-GIL wins |
| --- | --- | --- |
| single-thread baseline | 8 | 0 |
| best duration | 6 | 2 |
| peak speedup | 2 | 4 |
| speedup at max cores | 5 | 3 |


</details>

### Intel(R) Xeon(R) Processor (x86_64, 4 logical cores)

Runs: 20 total, 20 successful, 0 failed

#### Most efficient (absolute speed)

| Rank | GIL | Distribution | Joblib backend | BLAS | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | loky | MKL (intel) | 9.70s | 6.52s (1.49x) | 3.93s (2.47x) | [e265d3d1-03f7-42e7-b4fa-f21b276715ad](results/regression_pipeline_tuning/20261223T115346_e265d3d1-03f7-42e7-b4fa-f21b276715ad.json) |
| #2 | no-gil | conda-forge | threading | MKL (intel) | 10.52s | 6.56s (1.60x) | 3.96s (2.66x) | [cdecd410-b58a-4afe-85a6-f32404b677bd](results/regression_pipeline_tuning/20261223T114906_cdecd410-b58a-4afe-85a6-f32404b677bd.json) |
| #3 | no-gil | conda-forge | threading | MKL (tbb) | 10.44s | 6.44s (1.62x) | 3.97s (2.63x) | [e2d36c9a-dd5a-44b3-9008-2dca9dd1b5e8](results/regression_pipeline_tuning/20261223T115040_e2d36c9a-dd5a-44b3-9008-2dca9dd1b5e8.json) |

#### Slowest (absolute duration at any n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Duration | Run |
| --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 11.26s @ n_jobs=1 | [4befa824-73f0-4b58-9df5-3a710ab4e8df](results/regression_pipeline_tuning/20261223T114408_4befa824-73f0-4b58-9df5-3a710ab4e8df.json) |
| #2 | no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 11.25s @ n_jobs=1 | [a6792d62-4783-4bf4-8d44-37162d38a889](results/regression_pipeline_tuning/20261223T114115_a6792d62-4783-4bf4-8d44-37162d38a889.json) |
| #3 | no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 10.99s @ n_jobs=1 | [723edd54-7142-4cf5-9cbe-b9cd102fc1d9](results/regression_pipeline_tuning/20261223T114306_723edd54-7142-4cf5-9cbe-b9cd102fc1d9.json) |

#### Best scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Speedup | Parallel efficiency | Duration | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 2.69x | 0.67 | 4.18s @ n_jobs=4 | 11.26s | 6.76s (1.67x) | 4.18s (2.69x) | [4befa824-73f0-4b58-9df5-3a710ab4e8df](results/regression_pipeline_tuning/20261223T114408_4befa824-73f0-4b58-9df5-3a710ab4e8df.json) |
| #2 | no-gil | conda-forge | threading | MKL (intel) | 2.66x | 0.66 | 3.96s @ n_jobs=4 | 10.52s | 6.56s (1.60x) | 3.96s (2.66x) | [cdecd410-b58a-4afe-85a6-f32404b677bd](results/regression_pipeline_tuning/20261223T114906_cdecd410-b58a-4afe-85a6-f32404b677bd.json) |
| #3 | no-gil | conda-forge | threading | MKL (tbb) | 2.63x | 0.66 | 3.97s @ n_jobs=4 | 10.44s | 6.44s (1.62x) | 3.97s (2.63x) | [e2d36c9a-dd5a-44b3-9008-2dca9dd1b5e8](results/regression_pipeline_tuning/20261223T115040_e2d36c9a-dd5a-44b3-9008-2dca9dd1b5e8.json) |

#### Worst scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Peak speedup | Speedup @ max | Slowdown @ max | Max-core efficiency | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | threading | MKL (tbb) | 9.65s | 8.79s (1.10x) | 9.45s (1.02x) | 1.10x (8.79s @ n_jobs=2) | 1.02x (9.45s @ n_jobs=4) | 0.98x | 0.26 | [89028a6e-0c33-42ce-bdd4-fbfa0b1ae073](results/regression_pipeline_tuning/20261223T115500_89028a6e-0c33-42ce-bdd4-fbfa0b1ae073.json) |
| #2 | gil | conda-forge | threading | MKL (intel) | 9.48s | 8.77s (1.08x) | 8.95s (1.06x) | 1.08x (8.77s @ n_jobs=2) | 1.06x (8.95s @ n_jobs=4) | 0.94x | 0.26 | [040575b8-15f8-4fb5-a9b9-6384a82c9ffa](results/regression_pipeline_tuning/20261223T115408_040575b8-15f8-4fb5-a9b9-6384a82c9ffa.json) |
| #3 | gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 9.99s | 9.42s (1.06x) | 9.32s (1.07x) | 1.07x (9.32s @ n_jobs=4) | 1.07x (9.32s @ n_jobs=4) | 0.93x | 0.27 | [f6952ba1-0d4e-465f-b926-0766c8e58810](results/regression_pipeline_tuning/20261223T115127_f6952ba1-0d4e-465f-b926-0766c8e58810.json) |

<details>
<summary>Full results and GIL vs free-threading comparisons</summary>

#### All runs

| GIL | Distribution | Joblib backend | BLAS | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- |
| no-gil | conda-forge | loky | MKL (intel) | 10.33s | 7.39s (1.40x) | 4.52s (2.28x) | [e1d8a085-8fbd-4120-a3e5-096228493951](results/regression_pipeline_tuning/20261223T114810_e1d8a085-8fbd-4120-a3e5-096228493951.json) |
| no-gil | conda-forge | threading | MKL (intel) | 10.52s | 6.56s (1.60x) | 3.96s (2.66x) | [cdecd410-b58a-4afe-85a6-f32404b677bd](results/regression_pipeline_tuning/20261223T114906_cdecd410-b58a-4afe-85a6-f32404b677bd.json) |
| gil | conda-forge | loky | MKL (intel) | 9.70s | 6.52s (1.49x) | 3.93s (2.47x) | [e265d3d1-03f7-42e7-b4fa-f21b276715ad](results/regression_pipeline_tuning/20261223T115346_e265d3d1-03f7-42e7-b4fa-f21b276715ad.json) |
| gil | conda-forge | threading | MKL (intel) | 9.48s | 8.77s (1.08x) | 8.95s (1.06x) | [040575b8-15f8-4fb5-a9b9-6384a82c9ffa](results/regression_pipeline_tuning/20261223T115408_040575b8-15f8-4fb5-a9b9-6384a82c9ffa.json) |
| no-gil | conda-forge | loky | MKL (tbb) | 10.27s | 7.09s (1.45x) | 4.57s (2.25x) | [9d4e647e-bb52-4c14-b539-fc614684b97e](results/regression_pipeline_tuning/20261223T114953_9d4e647e-bb52-4c14-b539-fc614684b97e.json) |
| no-gil | conda-forge | threading | MKL (tbb) | 10.44s | 6.44s (1.62x) | 3.97s (2.63x) | [e2d36c9a-dd5a-44b3-9008-2dca9dd1b5e8](results/regression_pipeline_tuning/20261223T115040_e2d36c9a-dd5a-44b3-9008-2dca9dd1b5e8.json) |
| gil | conda-forge | loky | MKL (tbb) | 9.73s | 6.38s (1.52x) | 4.02s (2.42x) | [b99b4c4d-9ba3-4801-abc9-99dbb9b5a9eb](results/regression_pipeline_tuning/20261223T115437_b99b4c4d-9ba3-4801-abc9-99dbb9b5a9eb.json) |
| gil | conda-forge | threading | MKL (tbb) | 9.65s | 8.79s (1.10x) | 9.45s (1.02x) | [89028a6e-0c33-42ce-bdd4-fbfa0b1ae073](results/regression_pipeline_tuning/20261223T115500_89028a6e-0c33-42ce-bdd4-fbfa0b1ae073.json) |
| no-gil | conda-forge | loky | OpenBLAS (Cooperlake, openmp) | 10.92s | 7.81s (1.40x) | 4.75s (2.30x) | [fdc5791f-ac3a-463c-be7c-d73d85d2fa34](results/regression_pipeline_tuning/20261223T114457_fdc5791f-ac3a-463c-be7c-d73d85d2fa34.json) |
| no-gil | conda-forge | threading | OpenBLAS (Cooperlake, openmp) | 10.71s | 6.85s (1.56x) | 4.08s (2.63x) | [f6ac545a-98b6-43f8-adbb-45dd1ce832d4](results/regression_pipeline_tuning/20261223T114722_f6ac545a-98b6-43f8-adbb-45dd1ce832d4.json) |
| gil | conda-forge | loky | OpenBLAS (Cooperlake, openmp) | 10.26s | 6.96s (1.48x) | 4.14s (2.48x) | [2c3d4422-56a9-4004-9170-2656dd39f6f8](results/regression_pipeline_tuning/20261223T115251_2c3d4422-56a9-4004-9170-2656dd39f6f8.json) |
| gil | conda-forge | threading | OpenBLAS (Cooperlake, openmp) | 10.29s | 9.39s (1.10x) | 9.17s (1.12x) | [43548f79-ae8a-4675-bb69-0a7fb05758a8](results/regression_pipeline_tuning/20261223T115315_43548f79-ae8a-4675-bb69-0a7fb05758a8.json) |
| no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 10.99s | 7.61s (1.44x) | 4.57s (2.40x) | [723edd54-7142-4cf5-9cbe-b9cd102fc1d9](results/regression_pipeline_tuning/20261223T114306_723edd54-7142-4cf5-9cbe-b9cd102fc1d9.json) |
| no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 11.26s | 6.76s (1.67x) | 4.18s (2.69x) | [4befa824-73f0-4b58-9df5-3a710ab4e8df](results/regression_pipeline_tuning/20261223T114408_4befa824-73f0-4b58-9df5-3a710ab4e8df.json) |
| gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 10.37s | 6.80s (1.52x) | 4.25s (2.44x) | [10a440bc-cc51-4acc-8c95-f68a24296d70](results/regression_pipeline_tuning/20261223T115158_10a440bc-cc51-4acc-8c95-f68a24296d70.json) |
| gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 10.11s | 9.20s (1.10x) | 9.01s (1.12x) | [937cd091-26c0-443d-a3b6-b7058356cbee](results/regression_pipeline_tuning/20261223T115222_937cd091-26c0-443d-a3b6-b7058356cbee.json) |
| no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 11.25s | 7.90s (1.42x) | 4.70s (2.40x) | [a6792d62-4783-4bf4-8d44-37162d38a889](results/regression_pipeline_tuning/20261223T114115_a6792d62-4783-4bf4-8d44-37162d38a889.json) |
| no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 10.72s | 6.80s (1.58x) | 4.09s (2.62x) | [3064ab0f-bf5d-45c7-aa78-7ca6ed5b5614](results/regression_pipeline_tuning/20261223T114217_3064ab0f-bf5d-45c7-aa78-7ca6ed5b5614.json) |
| gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 10.38s | 6.92s (1.50x) | 4.14s (2.51x) | [b9f334bf-cc59-43e7-a5e5-feb8fdf144f3](results/regression_pipeline_tuning/20261223T115103_b9f334bf-cc59-43e7-a5e5-feb8fdf144f3.json) |
| gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 9.99s | 9.42s (1.06x) | 9.32s (1.07x) | [f6952ba1-0d4e-465f-b926-0766c8e58810](results/regression_pipeline_tuning/20261223T115127_f6952ba1-0d4e-465f-b926-0766c8e58810.json) |

#### GIL vs free-threading comparisons

| Stack / backend | Metric | GIL | No-GIL | Verdict |
| --- | --- | --- | --- | --- |
| mkl / loky | single-thread baseline | 9.70s | 10.33s | gil 1.06x faster |
| mkl / loky | best duration | 3.93s @ n_jobs=4 | 4.52s @ n_jobs=4 | gil 1.15x faster |
| mkl / loky | peak speedup | 2.47x (3.93s @ n_jobs=4) | 2.28x (4.52s @ n_jobs=4) | gil 1.08x better |
| mkl / loky | speedup at max cores | 2.47x (3.93s @ n_jobs=4) | 2.28x (4.52s @ n_jobs=4) | gil 1.08x better |
| mkl / threading | single-thread baseline | 9.48s | 10.52s | gil 1.11x faster |
| mkl / threading | best duration | 8.77s @ n_jobs=2 | 3.96s @ n_jobs=4 | no-gil 2.21x faster |
| mkl / threading | peak speedup | 1.08x (8.77s @ n_jobs=2) | 2.66x (3.96s @ n_jobs=4) | no-gil 2.46x better |
| mkl / threading | speedup at max cores | 1.06x (8.95s @ n_jobs=4) | 2.66x (3.96s @ n_jobs=4) | no-gil 2.51x better |
| mkl-tbb / loky | single-thread baseline | 9.73s | 10.27s | gil 1.06x faster |
| mkl-tbb / loky | best duration | 4.02s @ n_jobs=4 | 4.57s @ n_jobs=4 | gil 1.14x faster |
| mkl-tbb / loky | peak speedup | 2.42x (4.02s @ n_jobs=4) | 2.25x (4.57s @ n_jobs=4) | gil 1.08x better |
| mkl-tbb / loky | speedup at max cores | 2.42x (4.02s @ n_jobs=4) | 2.25x (4.57s @ n_jobs=4) | gil 1.08x better |
| mkl-tbb / threading | single-thread baseline | 9.65s | 10.44s | gil 1.08x faster |
| mkl-tbb / threading | best duration | 8.79s @ n_jobs=2 | 3.97s @ n_jobs=4 | no-gil 2.21x faster |
| mkl-tbb / threading | peak speedup | 1.10x (8.79s @ n_jobs=2) | 2.63x (3.97s @ n_jobs=4) | no-gil 2.40x better |
| mkl-tbb / threading | speedup at max cores | 1.02x (9.45s @ n_jobs=4) | 2.63x (3.97s @ n_jobs=4) | no-gil 2.58x better |
| openblas-openmp / loky | single-thread baseline | 10.26s | 10.92s | gil 1.06x faster |
| openblas-openmp / loky | best duration | 4.14s @ n_jobs=4 | 4.75s @ n_jobs=4 | gil 1.15x faster |
| openblas-openmp / loky | peak speedup | 2.48x (4.14s @ n_jobs=4) | 2.30x (4.75s @ n_jobs=4) | gil 1.08x better |
| openblas-openmp / loky | speedup at max cores | 2.48x (4.14s @ n_jobs=4) | 2.30x (4.75s @ n_jobs=4) | gil 1.08x better |
| openblas-openmp / threading | single-thread baseline | 10.29s | 10.71s | gil 1.04x faster |
| openblas-openmp / threading | best duration | 9.17s @ n_jobs=4 | 4.08s @ n_jobs=4 | no-gil 2.25x faster |
| openblas-openmp / threading | peak speedup | 1.12x (9.17s @ n_jobs=4) | 2.63x (4.08s @ n_jobs=4) | no-gil 2.34x better |
| openblas-openmp / threading | speedup at max cores | 1.12x (9.17s @ n_jobs=4) | 2.63x (4.08s @ n_jobs=4) | no-gil 2.34x better |
| openblas-pthreads / loky | single-thread baseline | 10.37s | 10.99s | gil 1.06x faster |
| openblas-pthreads / loky | best duration | 4.25s @ n_jobs=4 | 4.57s @ n_jobs=4 | gil 1.08x faster |
| openblas-pthreads / loky | peak speedup | 2.44x (4.25s @ n_jobs=4) | 2.40x (4.57s @ n_jobs=4) | gil 1.02x better |
| openblas-pthreads / loky | speedup at max cores | 2.44x (4.25s @ n_jobs=4) | 2.40x (4.57s @ n_jobs=4) | gil 1.02x better |
| openblas-pthreads / threading | single-thread baseline | 10.11s | 11.26s | gil 1.11x faster |
| openblas-pthreads / threading | best duration | 9.01s @ n_jobs=4 | 4.18s @ n_jobs=4 | no-gil 2.15x faster |
| openblas-pthreads / threading | peak speedup | 1.12x (9.01s @ n_jobs=4) | 2.69x (4.18s @ n_jobs=4) | no-gil 2.40x better |
| openblas-pthreads / threading | speedup at max cores | 1.12x (9.01s @ n_jobs=4) | 2.69x (4.18s @ n_jobs=4) | no-gil 2.40x better |
| pypi / loky | single-thread baseline | 10.38s | 11.25s | gil 1.08x faster |
| pypi / loky | best duration | 4.14s @ n_jobs=4 | 4.70s @ n_jobs=4 | gil 1.13x faster |
| pypi / loky | peak speedup | 2.51x (4.14s @ n_jobs=4) | 2.40x (4.70s @ n_jobs=4) | gil 1.05x better |
| pypi / loky | speedup at max cores | 2.51x (4.14s @ n_jobs=4) | 2.40x (4.70s @ n_jobs=4) | gil 1.05x better |
| pypi / threading | single-thread baseline | 9.99s | 10.72s | gil 1.07x faster |
| pypi / threading | best duration | 9.32s @ n_jobs=4 | 4.09s @ n_jobs=4 | no-gil 2.28x faster |
| pypi / threading | peak speedup | 1.07x (9.32s @ n_jobs=4) | 2.62x (4.09s @ n_jobs=4) | no-gil 2.44x better |
| pypi / threading | speedup at max cores | 1.07x (9.32s @ n_jobs=4) | 2.62x (4.09s @ n_jobs=4) | no-gil 2.44x better |

##### Summary across paired stacks

| Metric | GIL wins | No-GIL wins |
| --- | --- | --- |
| single-thread baseline | 10 | 0 |
| best duration | 5 | 5 |
| peak speedup | 5 | 5 |
| speedup at max cores | 5 | 5 |


</details>

## HistGradientBoostingRegressor pipeline (OpenMP-heavy)

Loaded 8 result file(s) from `results/hgb_pipeline_tuning`.

### Intel(R) Xeon(R) Processor (x86_64, 4 logical cores)

Runs: 8 total, 8 successful, 0 failed

#### Most efficient (absolute speed)

| Rank | GIL | Distribution | Joblib backend | BLAS | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 84.30s | 56.13s (1.50x) | 39.09s (2.16x) | [f4deeec9-9df5-4f89-8cca-44d9642d92a3](results/hgb_pipeline_tuning/20261223T172737_f4deeec9-9df5-4f89-8cca-44d9642d92a3.json) |
| #2 | gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 84.35s | 56.53s (1.49x) | 39.40s (2.14x) | [245e750e-c322-4df6-b1ae-d6dad6ec93cc](results/hgb_pipeline_tuning/20261223T171406_245e750e-c322-4df6-b1ae-d6dad6ec93cc.json) |
| #3 | no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 86.59s | 64.91s (1.33x) | 40.14s (2.16x) | [861602c9-6d5e-44e4-8e2b-e63492894e2c](results/hgb_pipeline_tuning/20261223T171711_861602c9-6d5e-44e4-8e2b-e63492894e2c.json) |

#### Slowest (absolute duration at any n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Duration | Run |
| --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 87.06s @ n_jobs=1 | [b173882f-e2f2-4f37-b5a1-41b75ed2f883](results/hgb_pipeline_tuning/20261223T173042_b173882f-e2f2-4f37-b5a1-41b75ed2f883.json) |
| #2 | no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 86.84s @ n_jobs=1 | [f7f16601-b029-4f75-8689-bce8bdc3a5dd](results/hgb_pipeline_tuning/20261223T172026_f7f16601-b029-4f75-8689-bce8bdc3a5dd.json) |
| #3 | no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 86.70s @ n_jobs=1 | [9910338d-e89a-4bdc-a046-88eafe0b31d8](results/hgb_pipeline_tuning/20261223T173357_9910338d-e89a-4bdc-a046-88eafe0b31d8.json) |

#### Best scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Speedup | Parallel efficiency | Duration | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 2.16x | 0.54 | 40.32s @ n_jobs=4 | 87.06s | 64.61s (1.35x) | 40.32s (2.16x) | [b173882f-e2f2-4f37-b5a1-41b75ed2f883](results/hgb_pipeline_tuning/20261223T173042_b173882f-e2f2-4f37-b5a1-41b75ed2f883.json) |
| #2 | no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 2.16x | 0.54 | 40.14s @ n_jobs=4 | 86.59s | 64.91s (1.33x) | 40.14s (2.16x) | [861602c9-6d5e-44e4-8e2b-e63492894e2c](results/hgb_pipeline_tuning/20261223T171711_861602c9-6d5e-44e4-8e2b-e63492894e2c.json) |
| #3 | gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 2.16x | 0.54 | 39.09s @ n_jobs=4 | 84.30s | 56.13s (1.50x) | 39.09s (2.16x) | [f4deeec9-9df5-4f89-8cca-44d9642d92a3](results/hgb_pipeline_tuning/20261223T172737_f4deeec9-9df5-4f89-8cca-44d9642d92a3.json) |

#### Worst scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Peak speedup | Speedup @ max | Slowdown @ max | Max-core efficiency | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 84.25s | 81.97s (1.03x) | 70.52s (1.19x) | 1.19x (70.52s @ n_jobs=4) | 1.19x (70.52s @ n_jobs=4) | 0.84x | 0.30 | [913051a4-c6aa-454a-9788-e0066f057fcb](results/hgb_pipeline_tuning/20261223T172337_913051a4-c6aa-454a-9788-e0066f057fcb.json) |
| #2 | gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 84.74s | 83.12s (1.02x) | 69.91s (1.21x) | 1.21x (69.91s @ n_jobs=4) | 1.21x (69.91s @ n_jobs=4) | 0.83x | 0.30 | [307303b6-c17a-4b7a-b96c-87f5dc7ea559](results/hgb_pipeline_tuning/20261223T171005_307303b6-c17a-4b7a-b96c-87f5dc7ea559.json) |
| #3 | no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 86.84s | 58.18s (1.49x) | 40.97s (2.12x) | 2.12x (40.97s @ n_jobs=4) | 2.12x (40.97s @ n_jobs=4) | 0.47x | 0.53 | [f7f16601-b029-4f75-8689-bce8bdc3a5dd](results/hgb_pipeline_tuning/20261223T172026_f7f16601-b029-4f75-8689-bce8bdc3a5dd.json) |

<details>
<summary>Full results and GIL vs free-threading comparisons</summary>

#### All runs

| GIL | Distribution | Joblib backend | BLAS | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- |
| no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 86.70s | 58.63s (1.48x) | 40.72s (2.13x) | [9910338d-e89a-4bdc-a046-88eafe0b31d8](results/hgb_pipeline_tuning/20261223T173357_9910338d-e89a-4bdc-a046-88eafe0b31d8.json) |
| no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 87.06s | 64.61s (1.35x) | 40.32s (2.16x) | [b173882f-e2f2-4f37-b5a1-41b75ed2f883](results/hgb_pipeline_tuning/20261223T173042_b173882f-e2f2-4f37-b5a1-41b75ed2f883.json) |
| gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 84.30s | 56.13s (1.50x) | 39.09s (2.16x) | [f4deeec9-9df5-4f89-8cca-44d9642d92a3](results/hgb_pipeline_tuning/20261223T172737_f4deeec9-9df5-4f89-8cca-44d9642d92a3.json) |
| gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 84.25s | 81.97s (1.03x) | 70.52s (1.19x) | [913051a4-c6aa-454a-9788-e0066f057fcb](results/hgb_pipeline_tuning/20261223T172337_913051a4-c6aa-454a-9788-e0066f057fcb.json) |
| no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 86.84s | 58.18s (1.49x) | 40.97s (2.12x) | [f7f16601-b029-4f75-8689-bce8bdc3a5dd](results/hgb_pipeline_tuning/20261223T172026_f7f16601-b029-4f75-8689-bce8bdc3a5dd.json) |
| no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 86.59s | 64.91s (1.33x) | 40.14s (2.16x) | [861602c9-6d5e-44e4-8e2b-e63492894e2c](results/hgb_pipeline_tuning/20261223T171711_861602c9-6d5e-44e4-8e2b-e63492894e2c.json) |
| gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 84.35s | 56.53s (1.49x) | 39.40s (2.14x) | [245e750e-c322-4df6-b1ae-d6dad6ec93cc](results/hgb_pipeline_tuning/20261223T171406_245e750e-c322-4df6-b1ae-d6dad6ec93cc.json) |
| gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 84.74s | 83.12s (1.02x) | 69.91s (1.21x) | [307303b6-c17a-4b7a-b96c-87f5dc7ea559](results/hgb_pipeline_tuning/20261223T171005_307303b6-c17a-4b7a-b96c-87f5dc7ea559.json) |

#### GIL vs free-threading comparisons

| Stack / backend | Metric | GIL | No-GIL | Verdict |
| --- | --- | --- | --- | --- |
| openblas-pthreads / loky | single-thread baseline | 84.30s | 86.70s | gil 1.03x faster |
| openblas-pthreads / loky | best duration | 39.09s @ n_jobs=4 | 40.72s @ n_jobs=4 | gil 1.04x faster |
| openblas-pthreads / loky | peak speedup | 2.16x (39.09s @ n_jobs=4) | 2.13x (40.72s @ n_jobs=4) | gil 1.01x better |
| openblas-pthreads / loky | speedup at max cores | 2.16x (39.09s @ n_jobs=4) | 2.13x (40.72s @ n_jobs=4) | gil 1.01x better |
| openblas-pthreads / threading | single-thread baseline | 84.25s | 87.06s | gil 1.03x faster |
| openblas-pthreads / threading | best duration | 70.52s @ n_jobs=4 | 40.32s @ n_jobs=4 | no-gil 1.75x faster |
| openblas-pthreads / threading | peak speedup | 1.19x (70.52s @ n_jobs=4) | 2.16x (40.32s @ n_jobs=4) | no-gil 1.81x better |
| openblas-pthreads / threading | speedup at max cores | 1.19x (70.52s @ n_jobs=4) | 2.16x (40.32s @ n_jobs=4) | no-gil 1.81x better |
| pypi / loky | single-thread baseline | 84.35s | 86.84s | gil 1.03x faster |
| pypi / loky | best duration | 39.40s @ n_jobs=4 | 40.97s @ n_jobs=4 | gil 1.04x faster |
| pypi / loky | peak speedup | 2.14x (39.40s @ n_jobs=4) | 2.12x (40.97s @ n_jobs=4) | gil 1.01x better |
| pypi / loky | speedup at max cores | 2.14x (39.40s @ n_jobs=4) | 2.12x (40.97s @ n_jobs=4) | gil 1.01x better |
| pypi / threading | single-thread baseline | 84.74s | 86.59s | gil 1.02x faster |
| pypi / threading | best duration | 69.91s @ n_jobs=4 | 40.14s @ n_jobs=4 | no-gil 1.74x faster |
| pypi / threading | peak speedup | 1.21x (69.91s @ n_jobs=4) | 2.16x (40.14s @ n_jobs=4) | no-gil 1.78x better |
| pypi / threading | speedup at max cores | 1.21x (69.91s @ n_jobs=4) | 2.16x (40.14s @ n_jobs=4) | no-gil 1.78x better |

##### Summary across paired stacks

| Metric | GIL wins | No-GIL wins |
| --- | --- | --- |
| single-thread baseline | 4 | 0 |
| best duration | 2 | 2 |
| peak speedup | 2 | 2 |
| speedup at max cores | 2 | 2 |


</details>

