# Regression pipeline tuning results

Loaded 76 result file(s) from `/workspace/results/regression_pipeline_tuning`, kept 52 after deduplicating 24 older run(s) with the same hardware/setup.

## Apple M4 (arm64, 10 logical cores)

Runs: 16 total, 16 successful, 0 failed

### Most efficient (absolute speed)

| Rank | GIL | Distribution | Joblib backend | BLAS | Baseline | Best | Run |
| --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | Accelerate | 5.48s | 1.83s @ n_jobs=10 | [25a60178-1f56-43c7-b541-67a6d334d710](results/regression_pipeline_tuning/20261021T102328_25a60178-1f56-43c7-b541-67a6d334d710.json) |
| #2 | no-gil | conda-forge | threading | OpenBLAS (VORTEX, openmp) | 7.24s | 2.34s @ n_jobs=10 | [99d97bcf-92ac-4262-8cb9-6c54272683e1](results/regression_pipeline_tuning/20261021T102136_99d97bcf-92ac-4262-8cb9-6c54272683e1.json) |
| #3 | no-gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 14.53s | 2.55s @ n_jobs=10 | [638a1899-8dd9-4a78-b2d9-ac3b69038961](results/regression_pipeline_tuning/20261021T102237_638a1899-8dd9-4a78-b2d9-ac3b69038961.json) |

### Slowest (absolute duration at any n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Duration | Run |
| --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 41.15s @ n_jobs=8 | [bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5](results/regression_pipeline_tuning/20260630T163317_bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5.json) |
| #2 | gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 30.87s @ n_jobs=2 | [bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5](results/regression_pipeline_tuning/20260630T163317_bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5.json) |
| #3 | gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 28.15s @ n_jobs=4 | [bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5](results/regression_pipeline_tuning/20260630T163317_bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5.json) |

### Most efficient (scalability)

| Rank | GIL | Distribution | Joblib backend | BLAS | Speedup | Parallel efficiency | Duration | Baseline | Best | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 5.70x | 0.57 | 2.55s @ n_jobs=10 | 14.53s | 2.55s @ n_jobs=10 | [638a1899-8dd9-4a78-b2d9-ac3b69038961](results/regression_pipeline_tuning/20261021T102237_638a1899-8dd9-4a78-b2d9-ac3b69038961.json) |
| #2 | no-gil | conda-forge | loky | OpenBLAS (VORTEX, pthreads) | 3.42x | 0.34 | 3.62s @ n_jobs=10 | 12.37s | 3.62s @ n_jobs=10 | [f2fa0952-7924-43d2-8824-bfbbb8850294](results/regression_pipeline_tuning/20261021T102203_f2fa0952-7924-43d2-8824-bfbbb8850294.json) |
| #3 | no-gil | conda-forge | threading | OpenBLAS (VORTEX, openmp) | 3.09x | 0.31 | 2.34s @ n_jobs=10 | 7.24s | 2.34s @ n_jobs=10 | [99d97bcf-92ac-4262-8cb9-6c54272683e1](results/regression_pipeline_tuning/20261021T102136_99d97bcf-92ac-4262-8cb9-6c54272683e1.json) |

### Most problematic (lack of scalability)

| Rank | GIL | Distribution | Joblib backend | BLAS | Baseline | Best | Peak speedup | Speedup @ max | Slowdown @ max | Max-core efficiency | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 22.93s | 22.93s @ n_jobs=1 | 1.00x (22.93s @ n_jobs=1) | 0.56x (41.15s @ n_jobs=8) | 1.79x | 0.07 | [bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5](results/regression_pipeline_tuning/20260630T163317_bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5.json) |
| #2 | no-gil | pypi | threading | Accelerate | 7.11s | 4.70s @ n_jobs=4 | 1.51x (4.70s @ n_jobs=4) | 0.89x (8.02s @ n_jobs=8) | 1.13x | 0.11 | [31c0ff23-f0ce-4da9-9470-f28f5e26cef5](results/regression_pipeline_tuning/20260630T163223_31c0ff23-f0ce-4da9-9470-f28f5e26cef5.json) |
| #3 | gil | pypi | threading | Accelerate | 6.57s | 6.08s @ n_jobs=2 | 1.08x (6.08s @ n_jobs=2) | 0.94x (6.98s @ n_jobs=8) | 1.06x | 0.12 | [5a3dda15-7e5e-4b77-a544-ea40d8eace95](results/regression_pipeline_tuning/20260630T163131_5a3dda15-7e5e-4b77-a544-ea40d8eace95.json) |

<details>
<summary>Full results and GIL vs free-threading comparisons</summary>

### All runs

| GIL | Distribution | Joblib backend | BLAS | Baseline | Best | Peak speedup | Speedup @ max | Peak parallel efficiency | Max-core parallel efficiency | Slowdown @ max | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no-gil | conda-forge | loky | Accelerate | 5.81s | 2.96s @ n_jobs=4 | 1.96x (2.96s @ n_jobs=4) | 1.90x (3.06s @ n_jobs=10) | 0.49 | 0.19 | 0.53x | [e32c2cb1-103a-4009-95b4-b46dffe16e08](results/regression_pipeline_tuning/20261021T102309_e32c2cb1-103a-4009-95b4-b46dffe16e08.json) |
| no-gil | conda-forge | threading | Accelerate | 5.48s | 1.83s @ n_jobs=10 | 2.99x (1.83s @ n_jobs=10) | 2.99x (1.83s @ n_jobs=10) | 0.30 | 0.30 | 0.33x | [25a60178-1f56-43c7-b541-67a6d334d710](results/regression_pipeline_tuning/20261021T102328_25a60178-1f56-43c7-b541-67a6d334d710.json) |
| gil | conda-forge | loky | Accelerate | 7.52s | 5.13s @ n_jobs=8 | 1.47x (5.13s @ n_jobs=8) | 1.47x (5.13s @ n_jobs=8) | 0.18 | 0.18 | 0.68x | [2564caea-bde7-40b2-a705-1e18e9733fe7](results/regression_pipeline_tuning/20260630T164221_2564caea-bde7-40b2-a705-1e18e9733fe7.json) |
| gil | conda-forge | threading | Accelerate | 7.72s | 7.29s @ n_jobs=2 | 1.06x (7.29s @ n_jobs=2) | 0.97x (7.94s @ n_jobs=8) | 0.53 | 0.12 | 1.03x | [335b67a5-cac7-4726-bb3b-b37953c367af](results/regression_pipeline_tuning/20260630T164149_335b67a5-cac7-4726-bb3b-b37953c367af.json) |
| no-gil | conda-forge | loky | OpenBLAS (VORTEX, openmp) | 7.39s | 3.56s @ n_jobs=10 | 2.07x (3.56s @ n_jobs=10) | 2.07x (3.56s @ n_jobs=10) | 0.21 | 0.21 | 0.48x | [36adebdc-55dd-46e9-ad81-11022de75a25](results/regression_pipeline_tuning/20261021T102111_36adebdc-55dd-46e9-ad81-11022de75a25.json) |
| no-gil | conda-forge | threading | OpenBLAS (VORTEX, openmp) | 7.24s | 2.34s @ n_jobs=10 | 3.09x (2.34s @ n_jobs=10) | 3.09x (2.34s @ n_jobs=10) | 0.31 | 0.31 | 0.32x | [99d97bcf-92ac-4262-8cb9-6c54272683e1](results/regression_pipeline_tuning/20261021T102136_99d97bcf-92ac-4262-8cb9-6c54272683e1.json) |
| gil | conda-forge | loky | OpenBLAS (VORTEX, openmp) | 12.22s | 7.90s @ n_jobs=4 | 1.55x (7.90s @ n_jobs=4) | 1.49x (8.23s @ n_jobs=8) | 0.39 | 0.19 | 0.67x | [a1893585-e4f9-4fed-b426-843588251b4e](results/regression_pipeline_tuning/20260630T163958_a1893585-e4f9-4fed-b426-843588251b4e.json) |
| gil | conda-forge | threading | OpenBLAS (VORTEX, openmp) | 11.72s | 11.72s @ n_jobs=1 | 1.00x (11.72s @ n_jobs=1) | 1.00x (11.72s @ n_jobs=1) | 1.00 | 1.00 | 1.00x | [f5e206a4-b8fc-43dc-89d6-1904aaa2c426](results/regression_pipeline_tuning/20260630T163943_f5e206a4-b8fc-43dc-89d6-1904aaa2c426.json) |
| no-gil | conda-forge | loky | OpenBLAS (VORTEX, pthreads) | 12.37s | 3.62s @ n_jobs=10 | 3.42x (3.62s @ n_jobs=10) | 3.42x (3.62s @ n_jobs=10) | 0.34 | 0.34 | 0.29x | [f2fa0952-7924-43d2-8824-bfbbb8850294](results/regression_pipeline_tuning/20261021T102203_f2fa0952-7924-43d2-8824-bfbbb8850294.json) |
| no-gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 14.53s | 2.55s @ n_jobs=10 | 5.70x (2.55s @ n_jobs=10) | 5.70x (2.55s @ n_jobs=10) | 0.57 | 0.57 | 0.18x | [638a1899-8dd9-4a78-b2d9-ac3b69038961](results/regression_pipeline_tuning/20261021T102237_638a1899-8dd9-4a78-b2d9-ac3b69038961.json) |
| gil | conda-forge | loky | OpenBLAS (VORTEX, pthreads) | 22.50s | 8.45s @ n_jobs=8 | 2.66x (8.45s @ n_jobs=8) | 2.66x (8.45s @ n_jobs=8) | 0.33 | 0.33 | 0.38x | [d0182909-5e43-47e5-a5cb-c256a113a847](results/regression_pipeline_tuning/20260630T163524_d0182909-5e43-47e5-a5cb-c256a113a847.json) |
| gil | conda-forge | threading | OpenBLAS (VORTEX, pthreads) | 22.93s | 22.93s @ n_jobs=1 | 1.00x (22.93s @ n_jobs=1) | 0.56x (41.15s @ n_jobs=8) | 1.00 | 0.07 | 1.79x | [bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5](results/regression_pipeline_tuning/20260630T163317_bd0e6682-7b00-4263-a8e7-18e1f7ff7ce5.json) |
| no-gil | pypi | loky | Accelerate | 7.12s | 3.92s @ n_jobs=4 | 1.82x (3.92s @ n_jobs=4) | 1.32x (5.42s @ n_jobs=8) | 0.45 | 0.16 | 0.76x | [d43b8345-1dd3-4bb2-9037-45f9edcb8830](results/regression_pipeline_tuning/20260630T163248_d43b8345-1dd3-4bb2-9037-45f9edcb8830.json) |
| no-gil | pypi | threading | Accelerate | 7.11s | 4.70s @ n_jobs=4 | 1.51x (4.70s @ n_jobs=4) | 0.89x (8.02s @ n_jobs=8) | 0.38 | 0.11 | 1.13x | [31c0ff23-f0ce-4da9-9470-f28f5e26cef5](results/regression_pipeline_tuning/20260630T163223_31c0ff23-f0ce-4da9-9470-f28f5e26cef5.json) |
| gil | pypi | loky | Accelerate | 6.93s | 2.84s @ n_jobs=8 | 2.44x (2.84s @ n_jobs=8) | 2.44x (2.84s @ n_jobs=8) | 0.31 | 0.31 | 0.41x | [110c179e-51d2-4fc4-b5ac-e7bbd0583590](results/regression_pipeline_tuning/20260630T163158_110c179e-51d2-4fc4-b5ac-e7bbd0583590.json) |
| gil | pypi | threading | Accelerate | 6.57s | 6.08s @ n_jobs=2 | 1.08x (6.08s @ n_jobs=2) | 0.94x (6.98s @ n_jobs=8) | 0.54 | 0.12 | 1.06x | [5a3dda15-7e5e-4b77-a544-ea40d8eace95](results/regression_pipeline_tuning/20260630T163131_5a3dda15-7e5e-4b77-a544-ea40d8eace95.json) |

### GIL vs free-threading comparisons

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

#### Summary across paired stacks

| Metric | GIL wins | No-GIL wins |
| --- | --- | --- |
| single-thread baseline | 2 | 6 |
| best duration | 1 | 7 |
| peak speedup | 1 | 7 |
| speedup at max cores | 2 | 6 |


</details>

## Intel(R) Core(TM) Ultra X7 358H (x86_64, 16 logical cores)

Runs: 16 total, 16 successful, 0 failed

### Most efficient (absolute speed)

| Rank | GIL | Distribution | Joblib backend | BLAS | Baseline | Best | Run |
| --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | loky | OpenBLAS (Haswell, openmp) | 8.25s | 1.76s @ n_jobs=16 | [7dafeda5-8947-4f73-b7b3-0f46aafeabe5](results/regression_pipeline_tuning/20260630T121737_7dafeda5-8947-4f73-b7b3-0f46aafeabe5.json) |
| #2 | gil | conda-forge | loky | MKL (intel) | 8.53s | 1.76s @ n_jobs=16 | [583d411c-8ccf-4e82-be79-806aedb756e9](results/regression_pipeline_tuning/20260630T122116_583d411c-8ccf-4e82-be79-806aedb756e9.json) |
| #3 | no-gil | conda-forge | loky | MKL (intel) | 10.32s | 2.10s @ n_jobs=16 | [dc92a4d4-3f1b-449f-b999-7aad18f7c8fc](results/regression_pipeline_tuning/20260630T122251_dc92a4d4-3f1b-449f-b999-7aad18f7c8fc.json) |

### Slowest (absolute duration at any n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Duration | Run |
| --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | MKL (intel) | 32.96s @ n_jobs=16 | [7ae1d70f-b9d1-48d0-9a7b-87d432594d1c](results/regression_pipeline_tuning/20260630T122140_7ae1d70f-b9d1-48d0-9a7b-87d432594d1c.json) |
| #2 | no-gil | conda-forge | threading | OpenBLAS (Haswell, openmp) | 30.74s @ n_jobs=16 | [5fffc163-ee00-4640-9d26-b89ab729c80f](results/regression_pipeline_tuning/20260630T121801_5fffc163-ee00-4640-9d26-b89ab729c80f.json) |
| #3 | gil | conda-forge | threading | OpenBLAS (Haswell, openmp) | 25.86s @ n_jobs=16 | [d9b19d91-1ab2-4c9f-a66d-f1502276d58e](results/regression_pipeline_tuning/20260630T121618_d9b19d91-1ab2-4c9f-a66d-f1502276d58e.json) |

### Most efficient (scalability)

| Rank | GIL | Distribution | Joblib backend | BLAS | Speedup | Parallel efficiency | Duration | Baseline | Best | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | loky | MKL (intel) | 4.91x | 0.31 | 2.10s @ n_jobs=16 | 10.32s | 2.10s @ n_jobs=16 | [dc92a4d4-3f1b-449f-b999-7aad18f7c8fc](results/regression_pipeline_tuning/20260630T122251_dc92a4d4-3f1b-449f-b999-7aad18f7c8fc.json) |
| #2 | gil | conda-forge | loky | MKL (intel) | 4.83x | 0.30 | 1.76s @ n_jobs=16 | 8.53s | 1.76s @ n_jobs=16 | [583d411c-8ccf-4e82-be79-806aedb756e9](results/regression_pipeline_tuning/20260630T122116_583d411c-8ccf-4e82-be79-806aedb756e9.json) |
| #3 | gil | conda-forge | loky | OpenBLAS (Haswell, openmp) | 4.69x | 0.29 | 1.76s @ n_jobs=16 | 8.25s | 1.76s @ n_jobs=16 | [7dafeda5-8947-4f73-b7b3-0f46aafeabe5](results/regression_pipeline_tuning/20260630T121737_7dafeda5-8947-4f73-b7b3-0f46aafeabe5.json) |

### Most problematic (lack of scalability)

| Rank | GIL | Distribution | Joblib backend | BLAS | Baseline | Best | Peak speedup | Speedup @ max | Slowdown @ max | Max-core efficiency | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | MKL (intel) | 10.42s | 6.54s @ n_jobs=4 | 1.59x (6.54s @ n_jobs=4) | 0.32x (32.96s @ n_jobs=16) | 3.16x | 0.02 | [7ae1d70f-b9d1-48d0-9a7b-87d432594d1c](results/regression_pipeline_tuning/20260630T122140_7ae1d70f-b9d1-48d0-9a7b-87d432594d1c.json) |
| #2 | gil | conda-forge | threading | OpenBLAS (Haswell, openmp) | 8.26s | 8.26s @ n_jobs=1 | 1.00x (8.26s @ n_jobs=1) | 0.32x (25.86s @ n_jobs=16) | 3.13x | 0.02 | [d9b19d91-1ab2-4c9f-a66d-f1502276d58e](results/regression_pipeline_tuning/20260630T121618_d9b19d91-1ab2-4c9f-a66d-f1502276d58e.json) |
| #3 | no-gil | conda-forge | threading | OpenBLAS (Haswell, openmp) | 10.30s | 8.24s @ n_jobs=2 | 1.25x (8.24s @ n_jobs=2) | 0.34x (30.74s @ n_jobs=16) | 2.98x | 0.02 | [5fffc163-ee00-4640-9d26-b89ab729c80f](results/regression_pipeline_tuning/20260630T121801_5fffc163-ee00-4640-9d26-b89ab729c80f.json) |

<details>
<summary>Full results and GIL vs free-threading comparisons</summary>

### All runs

| GIL | Distribution | Joblib backend | BLAS | Baseline | Best | Peak speedup | Speedup @ max | Peak parallel efficiency | Max-core parallel efficiency | Slowdown @ max | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no-gil | conda-forge | loky | MKL (intel) | 10.32s | 2.10s @ n_jobs=16 | 4.91x (2.10s @ n_jobs=16) | 4.91x (2.10s @ n_jobs=16) | 0.31 | 0.31 | 0.20x | [dc92a4d4-3f1b-449f-b999-7aad18f7c8fc](results/regression_pipeline_tuning/20260630T122251_dc92a4d4-3f1b-449f-b999-7aad18f7c8fc.json) |
| no-gil | conda-forge | threading | MKL (intel) | 10.42s | 6.54s @ n_jobs=4 | 1.59x (6.54s @ n_jobs=4) | 0.32x (32.96s @ n_jobs=16) | 0.40 | 0.02 | 3.16x | [7ae1d70f-b9d1-48d0-9a7b-87d432594d1c](results/regression_pipeline_tuning/20260630T122140_7ae1d70f-b9d1-48d0-9a7b-87d432594d1c.json) |
| gil | conda-forge | loky | MKL (intel) | 8.53s | 1.76s @ n_jobs=16 | 4.83x (1.76s @ n_jobs=16) | 4.83x (1.76s @ n_jobs=16) | 0.30 | 0.30 | 0.21x | [583d411c-8ccf-4e82-be79-806aedb756e9](results/regression_pipeline_tuning/20260630T122116_583d411c-8ccf-4e82-be79-806aedb756e9.json) |
| gil | conda-forge | threading | MKL (intel) | 8.71s | 8.71s @ n_jobs=1 | 1.00x (8.71s @ n_jobs=1) | 0.35x (24.77s @ n_jobs=16) | 1.00 | 0.02 | 2.84x | [4e3e99f8-36e2-4edd-8f3c-8fa9c6dd1a0d](results/regression_pipeline_tuning/20260630T121951_4e3e99f8-36e2-4edd-8f3c-8fa9c6dd1a0d.json) |
| no-gil | conda-forge | loky | OpenBLAS (Haswell, openmp) | 10.18s | 2.74s @ n_jobs=8 | 3.72x (2.74s @ n_jobs=8) | 3.01x (3.39s @ n_jobs=16) | 0.46 | 0.19 | 0.33x | [d353ceb2-b6ff-496d-bbb5-1ca0fc9f1639](results/regression_pipeline_tuning/20260630T121920_d353ceb2-b6ff-496d-bbb5-1ca0fc9f1639.json) |
| no-gil | conda-forge | threading | OpenBLAS (Haswell, openmp) | 10.30s | 8.24s @ n_jobs=2 | 1.25x (8.24s @ n_jobs=2) | 0.34x (30.74s @ n_jobs=16) | 0.63 | 0.02 | 2.98x | [5fffc163-ee00-4640-9d26-b89ab729c80f](results/regression_pipeline_tuning/20260630T121801_5fffc163-ee00-4640-9d26-b89ab729c80f.json) |
| gil | conda-forge | loky | OpenBLAS (Haswell, openmp) | 8.25s | 1.76s @ n_jobs=16 | 4.69x (1.76s @ n_jobs=16) | 4.69x (1.76s @ n_jobs=16) | 0.29 | 0.29 | 0.21x | [7dafeda5-8947-4f73-b7b3-0f46aafeabe5](results/regression_pipeline_tuning/20260630T121737_7dafeda5-8947-4f73-b7b3-0f46aafeabe5.json) |
| gil | conda-forge | threading | OpenBLAS (Haswell, openmp) | 8.26s | 8.26s @ n_jobs=1 | 1.00x (8.26s @ n_jobs=1) | 0.32x (25.86s @ n_jobs=16) | 1.00 | 0.02 | 3.13x | [d9b19d91-1ab2-4c9f-a66d-f1502276d58e](results/regression_pipeline_tuning/20260630T121618_d9b19d91-1ab2-4c9f-a66d-f1502276d58e.json) |
| no-gil | conda-forge | loky | OpenBLAS (Haswell, pthreads) | 12.29s | 3.27s @ n_jobs=16 | 3.76x (3.27s @ n_jobs=16) | 3.76x (3.27s @ n_jobs=16) | 0.23 | 0.23 | 0.27x | [5bcea684-297c-4924-88cf-f032efe74b87](results/regression_pipeline_tuning/20260630T121540_5bcea684-297c-4924-88cf-f032efe74b87.json) |
| no-gil | conda-forge | threading | OpenBLAS (Haswell, pthreads) | 12.19s | 12.19s @ n_jobs=1 | 1.00x (12.19s @ n_jobs=1) | 0.55x (22.24s @ n_jobs=16) | 1.00 | 0.03 | 1.82x | [0c0bf7a7-b8ca-4feb-9050-fe8af0363464](results/regression_pipeline_tuning/20260630T121418_0c0bf7a7-b8ca-4feb-9050-fe8af0363464.json) |
| gil | conda-forge | loky | OpenBLAS (Haswell, pthreads) | 10.57s | 2.85s @ n_jobs=16 | 3.71x (2.85s @ n_jobs=16) | 3.71x (2.85s @ n_jobs=16) | 0.23 | 0.23 | 0.27x | [888ff5a2-cecd-492b-bc39-61d1969ed2c3](results/regression_pipeline_tuning/20260630T121345_888ff5a2-cecd-492b-bc39-61d1969ed2c3.json) |
| gil | conda-forge | threading | OpenBLAS (Haswell, pthreads) | 10.34s | 10.34s @ n_jobs=1 | 1.00x (10.34s @ n_jobs=1) | 0.66x (15.68s @ n_jobs=16) | 1.00 | 0.04 | 1.52x | [fcfa8ee5-cacb-4f57-ac7c-77936d89267a](results/regression_pipeline_tuning/20260630T121237_fcfa8ee5-cacb-4f57-ac7c-77936d89267a.json) |
| no-gil | pypi | loky | OpenBLAS (Haswell, pthreads) | 12.26s | 3.20s @ n_jobs=16 | 3.84x (3.20s @ n_jobs=16) | 3.84x (3.20s @ n_jobs=16) | 0.24 | 0.24 | 0.26x | [73ece25f-309b-4bed-a825-715ff20d2c73](results/regression_pipeline_tuning/20260630T121158_73ece25f-309b-4bed-a825-715ff20d2c73.json) |
| no-gil | pypi | threading | OpenBLAS (Haswell, pthreads) | 11.31s | 11.31s @ n_jobs=1 | 1.00x (11.31s @ n_jobs=1) | 0.54x (20.94s @ n_jobs=16) | 1.00 | 0.03 | 1.85x | [88cb30e8-bf45-4b01-b3e0-02ea55c05cee](results/regression_pipeline_tuning/20260630T121043_88cb30e8-bf45-4b01-b3e0-02ea55c05cee.json) |
| gil | pypi | loky | OpenBLAS (Haswell, pthreads) | 10.34s | 2.42s @ n_jobs=16 | 4.27x (2.42s @ n_jobs=16) | 4.27x (2.42s @ n_jobs=16) | 0.27 | 0.27 | 0.23x | [fa2454ef-cd46-4d37-996e-3b0cd4efc760](results/regression_pipeline_tuning/20260630T121011_fa2454ef-cd46-4d37-996e-3b0cd4efc760.json) |
| gil | pypi | threading | OpenBLAS (Haswell, pthreads) | 7.81s | 7.81s @ n_jobs=1 | 1.00x (7.81s @ n_jobs=1) | 0.56x (14.01s @ n_jobs=16) | 1.00 | 0.03 | 1.79x | [5f771075-b4b8-44a1-8d3b-9528d940fce2](results/regression_pipeline_tuning/20260630T120917_5f771075-b4b8-44a1-8d3b-9528d940fce2.json) |

### GIL vs free-threading comparisons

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

#### Summary across paired stacks

| Metric | GIL wins | No-GIL wins |
| --- | --- | --- |
| single-thread baseline | 8 | 0 |
| best duration | 6 | 2 |
| peak speedup | 2 | 4 |
| speedup at max cores | 5 | 3 |


</details>

## Intel(R) Xeon(R) Processor (x86_64, 4 logical cores)

Runs: 20 total, 20 successful, 0 failed

### Most efficient (absolute speed)

| Rank | GIL | Distribution | Joblib backend | BLAS | Baseline | Best | Run |
| --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | loky | MKL (intel) | 9.70s | 3.93s @ n_jobs=4 | [e265d3d1-03f7-42e7-b4fa-f21b276715ad](results/regression_pipeline_tuning/20261223T115346_e265d3d1-03f7-42e7-b4fa-f21b276715ad.json) |
| #2 | no-gil | conda-forge | threading | MKL (intel) | 10.52s | 3.96s @ n_jobs=4 | [cdecd410-b58a-4afe-85a6-f32404b677bd](results/regression_pipeline_tuning/20261223T114906_cdecd410-b58a-4afe-85a6-f32404b677bd.json) |
| #3 | no-gil | conda-forge | threading | MKL (tbb) | 10.44s | 3.97s @ n_jobs=4 | [e2d36c9a-dd5a-44b3-9008-2dca9dd1b5e8](results/regression_pipeline_tuning/20261223T115040_e2d36c9a-dd5a-44b3-9008-2dca9dd1b5e8.json) |

### Slowest (absolute duration at any n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Duration | Run |
| --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 11.26s @ n_jobs=1 | [4befa824-73f0-4b58-9df5-3a710ab4e8df](results/regression_pipeline_tuning/20261223T114408_4befa824-73f0-4b58-9df5-3a710ab4e8df.json) |
| #2 | no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 11.25s @ n_jobs=1 | [a6792d62-4783-4bf4-8d44-37162d38a889](results/regression_pipeline_tuning/20261223T114115_a6792d62-4783-4bf4-8d44-37162d38a889.json) |
| #3 | no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 10.99s @ n_jobs=1 | [723edd54-7142-4cf5-9cbe-b9cd102fc1d9](results/regression_pipeline_tuning/20261223T114306_723edd54-7142-4cf5-9cbe-b9cd102fc1d9.json) |

### Most efficient (scalability)

| Rank | GIL | Distribution | Joblib backend | BLAS | Speedup | Parallel efficiency | Duration | Baseline | Best | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 2.69x | 0.67 | 4.18s @ n_jobs=4 | 11.26s | 4.18s @ n_jobs=4 | [4befa824-73f0-4b58-9df5-3a710ab4e8df](results/regression_pipeline_tuning/20261223T114408_4befa824-73f0-4b58-9df5-3a710ab4e8df.json) |
| #2 | no-gil | conda-forge | threading | MKL (intel) | 2.66x | 0.66 | 3.96s @ n_jobs=4 | 10.52s | 3.96s @ n_jobs=4 | [cdecd410-b58a-4afe-85a6-f32404b677bd](results/regression_pipeline_tuning/20261223T114906_cdecd410-b58a-4afe-85a6-f32404b677bd.json) |
| #3 | no-gil | conda-forge | threading | MKL (tbb) | 2.63x | 0.66 | 3.97s @ n_jobs=4 | 10.44s | 3.97s @ n_jobs=4 | [e2d36c9a-dd5a-44b3-9008-2dca9dd1b5e8](results/regression_pipeline_tuning/20261223T115040_e2d36c9a-dd5a-44b3-9008-2dca9dd1b5e8.json) |

### Most problematic (lack of scalability)

| Rank | GIL | Distribution | Joblib backend | BLAS | Baseline | Best | Peak speedup | Speedup @ max | Slowdown @ max | Max-core efficiency | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | threading | MKL (tbb) | 9.65s | 8.79s @ n_jobs=2 | 1.10x (8.79s @ n_jobs=2) | 1.02x (9.45s @ n_jobs=4) | 0.98x | 0.26 | [89028a6e-0c33-42ce-bdd4-fbfa0b1ae073](results/regression_pipeline_tuning/20261223T115500_89028a6e-0c33-42ce-bdd4-fbfa0b1ae073.json) |
| #2 | gil | conda-forge | threading | MKL (intel) | 9.48s | 8.77s @ n_jobs=2 | 1.08x (8.77s @ n_jobs=2) | 1.06x (8.95s @ n_jobs=4) | 0.94x | 0.26 | [040575b8-15f8-4fb5-a9b9-6384a82c9ffa](results/regression_pipeline_tuning/20261223T115408_040575b8-15f8-4fb5-a9b9-6384a82c9ffa.json) |
| #3 | gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 9.99s | 9.32s @ n_jobs=4 | 1.07x (9.32s @ n_jobs=4) | 1.07x (9.32s @ n_jobs=4) | 0.93x | 0.27 | [f6952ba1-0d4e-465f-b926-0766c8e58810](results/regression_pipeline_tuning/20261223T115127_f6952ba1-0d4e-465f-b926-0766c8e58810.json) |

<details>
<summary>Full results and GIL vs free-threading comparisons</summary>

### All runs

| GIL | Distribution | Joblib backend | BLAS | Baseline | Best | Peak speedup | Speedup @ max | Peak parallel efficiency | Max-core parallel efficiency | Slowdown @ max | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no-gil | conda-forge | loky | MKL (intel) | 10.33s | 4.52s @ n_jobs=4 | 2.28x (4.52s @ n_jobs=4) | 2.28x (4.52s @ n_jobs=4) | 0.57 | 0.57 | 0.44x | [e1d8a085-8fbd-4120-a3e5-096228493951](results/regression_pipeline_tuning/20261223T114810_e1d8a085-8fbd-4120-a3e5-096228493951.json) |
| no-gil | conda-forge | threading | MKL (intel) | 10.52s | 3.96s @ n_jobs=4 | 2.66x (3.96s @ n_jobs=4) | 2.66x (3.96s @ n_jobs=4) | 0.66 | 0.66 | 0.38x | [cdecd410-b58a-4afe-85a6-f32404b677bd](results/regression_pipeline_tuning/20261223T114906_cdecd410-b58a-4afe-85a6-f32404b677bd.json) |
| gil | conda-forge | loky | MKL (intel) | 9.70s | 3.93s @ n_jobs=4 | 2.47x (3.93s @ n_jobs=4) | 2.47x (3.93s @ n_jobs=4) | 0.62 | 0.62 | 0.41x | [e265d3d1-03f7-42e7-b4fa-f21b276715ad](results/regression_pipeline_tuning/20261223T115346_e265d3d1-03f7-42e7-b4fa-f21b276715ad.json) |
| gil | conda-forge | threading | MKL (intel) | 9.48s | 8.77s @ n_jobs=2 | 1.08x (8.77s @ n_jobs=2) | 1.06x (8.95s @ n_jobs=4) | 0.54 | 0.26 | 0.94x | [040575b8-15f8-4fb5-a9b9-6384a82c9ffa](results/regression_pipeline_tuning/20261223T115408_040575b8-15f8-4fb5-a9b9-6384a82c9ffa.json) |
| no-gil | conda-forge | loky | MKL (tbb) | 10.27s | 4.57s @ n_jobs=4 | 2.25x (4.57s @ n_jobs=4) | 2.25x (4.57s @ n_jobs=4) | 0.56 | 0.56 | 0.45x | [9d4e647e-bb52-4c14-b539-fc614684b97e](results/regression_pipeline_tuning/20261223T114953_9d4e647e-bb52-4c14-b539-fc614684b97e.json) |
| no-gil | conda-forge | threading | MKL (tbb) | 10.44s | 3.97s @ n_jobs=4 | 2.63x (3.97s @ n_jobs=4) | 2.63x (3.97s @ n_jobs=4) | 0.66 | 0.66 | 0.38x | [e2d36c9a-dd5a-44b3-9008-2dca9dd1b5e8](results/regression_pipeline_tuning/20261223T115040_e2d36c9a-dd5a-44b3-9008-2dca9dd1b5e8.json) |
| gil | conda-forge | loky | MKL (tbb) | 9.73s | 4.02s @ n_jobs=4 | 2.42x (4.02s @ n_jobs=4) | 2.42x (4.02s @ n_jobs=4) | 0.61 | 0.61 | 0.41x | [b99b4c4d-9ba3-4801-abc9-99dbb9b5a9eb](results/regression_pipeline_tuning/20261223T115437_b99b4c4d-9ba3-4801-abc9-99dbb9b5a9eb.json) |
| gil | conda-forge | threading | MKL (tbb) | 9.65s | 8.79s @ n_jobs=2 | 1.10x (8.79s @ n_jobs=2) | 1.02x (9.45s @ n_jobs=4) | 0.55 | 0.26 | 0.98x | [89028a6e-0c33-42ce-bdd4-fbfa0b1ae073](results/regression_pipeline_tuning/20261223T115500_89028a6e-0c33-42ce-bdd4-fbfa0b1ae073.json) |
| no-gil | conda-forge | loky | OpenBLAS (Cooperlake, openmp) | 10.92s | 4.75s @ n_jobs=4 | 2.30x (4.75s @ n_jobs=4) | 2.30x (4.75s @ n_jobs=4) | 0.58 | 0.58 | 0.43x | [fdc5791f-ac3a-463c-be7c-d73d85d2fa34](results/regression_pipeline_tuning/20261223T114457_fdc5791f-ac3a-463c-be7c-d73d85d2fa34.json) |
| no-gil | conda-forge | threading | OpenBLAS (Cooperlake, openmp) | 10.71s | 4.08s @ n_jobs=4 | 2.63x (4.08s @ n_jobs=4) | 2.63x (4.08s @ n_jobs=4) | 0.66 | 0.66 | 0.38x | [f6ac545a-98b6-43f8-adbb-45dd1ce832d4](results/regression_pipeline_tuning/20261223T114722_f6ac545a-98b6-43f8-adbb-45dd1ce832d4.json) |
| gil | conda-forge | loky | OpenBLAS (Cooperlake, openmp) | 10.26s | 4.14s @ n_jobs=4 | 2.48x (4.14s @ n_jobs=4) | 2.48x (4.14s @ n_jobs=4) | 0.62 | 0.62 | 0.40x | [2c3d4422-56a9-4004-9170-2656dd39f6f8](results/regression_pipeline_tuning/20261223T115251_2c3d4422-56a9-4004-9170-2656dd39f6f8.json) |
| gil | conda-forge | threading | OpenBLAS (Cooperlake, openmp) | 10.29s | 9.17s @ n_jobs=4 | 1.12x (9.17s @ n_jobs=4) | 1.12x (9.17s @ n_jobs=4) | 0.28 | 0.28 | 0.89x | [43548f79-ae8a-4675-bb69-0a7fb05758a8](results/regression_pipeline_tuning/20261223T115315_43548f79-ae8a-4675-bb69-0a7fb05758a8.json) |
| no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 10.99s | 4.57s @ n_jobs=4 | 2.40x (4.57s @ n_jobs=4) | 2.40x (4.57s @ n_jobs=4) | 0.60 | 0.60 | 0.42x | [723edd54-7142-4cf5-9cbe-b9cd102fc1d9](results/regression_pipeline_tuning/20261223T114306_723edd54-7142-4cf5-9cbe-b9cd102fc1d9.json) |
| no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 11.26s | 4.18s @ n_jobs=4 | 2.69x (4.18s @ n_jobs=4) | 2.69x (4.18s @ n_jobs=4) | 0.67 | 0.67 | 0.37x | [4befa824-73f0-4b58-9df5-3a710ab4e8df](results/regression_pipeline_tuning/20261223T114408_4befa824-73f0-4b58-9df5-3a710ab4e8df.json) |
| gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 10.37s | 4.25s @ n_jobs=4 | 2.44x (4.25s @ n_jobs=4) | 2.44x (4.25s @ n_jobs=4) | 0.61 | 0.61 | 0.41x | [10a440bc-cc51-4acc-8c95-f68a24296d70](results/regression_pipeline_tuning/20261223T115158_10a440bc-cc51-4acc-8c95-f68a24296d70.json) |
| gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 10.11s | 9.01s @ n_jobs=4 | 1.12x (9.01s @ n_jobs=4) | 1.12x (9.01s @ n_jobs=4) | 0.28 | 0.28 | 0.89x | [937cd091-26c0-443d-a3b6-b7058356cbee](results/regression_pipeline_tuning/20261223T115222_937cd091-26c0-443d-a3b6-b7058356cbee.json) |
| no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 11.25s | 4.70s @ n_jobs=4 | 2.40x (4.70s @ n_jobs=4) | 2.40x (4.70s @ n_jobs=4) | 0.60 | 0.60 | 0.42x | [a6792d62-4783-4bf4-8d44-37162d38a889](results/regression_pipeline_tuning/20261223T114115_a6792d62-4783-4bf4-8d44-37162d38a889.json) |
| no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 10.72s | 4.09s @ n_jobs=4 | 2.62x (4.09s @ n_jobs=4) | 2.62x (4.09s @ n_jobs=4) | 0.66 | 0.66 | 0.38x | [3064ab0f-bf5d-45c7-aa78-7ca6ed5b5614](results/regression_pipeline_tuning/20261223T114217_3064ab0f-bf5d-45c7-aa78-7ca6ed5b5614.json) |
| gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 10.38s | 4.14s @ n_jobs=4 | 2.51x (4.14s @ n_jobs=4) | 2.51x (4.14s @ n_jobs=4) | 0.63 | 0.63 | 0.40x | [b9f334bf-cc59-43e7-a5e5-feb8fdf144f3](results/regression_pipeline_tuning/20261223T115103_b9f334bf-cc59-43e7-a5e5-feb8fdf144f3.json) |
| gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 9.99s | 9.32s @ n_jobs=4 | 1.07x (9.32s @ n_jobs=4) | 1.07x (9.32s @ n_jobs=4) | 0.27 | 0.27 | 0.93x | [f6952ba1-0d4e-465f-b926-0766c8e58810](results/regression_pipeline_tuning/20261223T115127_f6952ba1-0d4e-465f-b926-0766c8e58810.json) |

### GIL vs free-threading comparisons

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

#### Summary across paired stacks

| Metric | GIL wins | No-GIL wins |
| --- | --- | --- |
| single-thread baseline | 10 | 0 |
| best duration | 5 | 5 |
| peak speedup | 5 | 5 |
| speedup at max cores | 5 | 5 |


</details>

