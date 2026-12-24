# Pipeline tuning results

Speedups (in parentheses) are relative to `n_jobs=1`. The parallel efficiency is the speedup at the largest measured `n_jobs` divided by that `n_jobs`.

## Nystroem + RidgeCV pipeline (BLAS-heavy)

Loaded 20 result file(s) from `results/regression_pipeline_tuning`.

### Intel(R) Xeon(R) 6975P-C (x86_64, 64 logical cores)

Runs: 20 total, 15 successful, 5 failed

#### Fastest (absolute duration at best n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | loky | MKL (intel) | 0.06 | 6.83s | 4.19s (1.63x) | 2.60s (2.63x) | 1.77s (3.86x) | 1.40s (4.89x) | 1.34s (5.11x) | 1.67s (4.09x) | [577acb6d-92bc-4c9f-b53a-cfeb492dadda](results/regression_pipeline_tuning/20261224T135819_577acb6d-92bc-4c9f-b53a-cfeb492dadda.json) |
| #2 | gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.08 | 8.94s | 5.15s (1.74x) | 2.96s (3.02x) | 2.11s (4.25x) | 1.59s (5.63x) | 1.49s (6.02x) | 1.70s (5.27x) | [b92ad885-681f-4583-a4e8-cd8e8e98050b](results/regression_pipeline_tuning/20261224T135119_b92ad885-681f-4583-a4e8-cd8e8e98050b.json) |
| #3 | gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.08 | 8.32s | 4.98s (1.67x) | 3.20s (2.60x) | 2.00s (4.16x) | 1.51s (5.49x) | 1.51s (5.52x) | 1.67s (4.99x) | [a0a2c704-dc78-4696-a06f-d67d3c60057e](results/regression_pipeline_tuning/20261224T134752_a0a2c704-dc78-4696-a06f-d67d3c60057e.json) |

#### Slowest (absolute duration at best n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | threading | OpenBLAS (Cooperlake, openmp) | 0.02 | 8.81s | 9.28s (0.95x) | 8.47s (1.04x) | 8.67s (1.02x) | 9.26s (0.95x) | 9.20s (0.96x) | 8.65s (1.02x) | [f726d76f-f9e8-4a28-9303-0041491b9c7c](results/regression_pipeline_tuning/20261224T135340_f726d76f-f9e8-4a28-9303-0041491b9c7c.json) |
| #2 | gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.02 | 8.53s | 7.37s (1.16x) | 7.65s (1.11x) | 8.77s (0.97x) | 11.61s (0.73x) | 9.16s (0.93x) | 8.58s (0.99x) | [c1c6c5b4-59ca-49bc-9cea-d1a6668827c1](results/regression_pipeline_tuning/20261224T134643_c1c6c5b4-59ca-49bc-9cea-d1a6668827c1.json) |
| #3 | gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.02 | 8.60s | 7.29s (1.18x) | 7.62s (1.13x) | 8.85s (0.97x) | 9.93s (0.87x) | 9.05s (0.95x) | 8.61s (1.00x) | [72e577a6-0eb7-44dd-87da-ba067f06ac71](results/regression_pipeline_tuning/20261224T135012_72e577a6-0eb7-44dd-87da-ba067f06ac71.json) |

#### Best scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.08 | 10.23s | 5.94s (1.72x) | 3.60s (2.84x) | 2.20s (4.64x) | 1.76s (5.81x) | 1.62s (6.33x) | 1.98s (5.16x) | [a669f69f-0480-4f30-ada4-d8b7e0e93597](results/regression_pipeline_tuning/20261224T135301_a669f69f-0480-4f30-ada4-d8b7e0e93597.json) |
| #2 | no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.08 | 9.85s | 6.00s (1.64x) | 3.39s (2.91x) | 2.27s (4.33x) | 1.72s (5.72x) | 1.61s (6.13x) | 1.99s (4.94x) | [21af39b0-2438-4ff7-906d-6d04bcc3eeb1](results/regression_pipeline_tuning/20261224T134933_21af39b0-2438-4ff7-906d-6d04bcc3eeb1.json) |
| #3 | gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.08 | 8.94s | 5.15s (1.74x) | 2.96s (3.02x) | 2.11s (4.25x) | 1.59s (5.63x) | 1.49s (6.02x) | 1.70s (5.27x) | [b92ad885-681f-4583-a4e8-cd8e8e98050b](results/regression_pipeline_tuning/20261224T135119_b92ad885-681f-4583-a4e8-cd8e8e98050b.json) |

#### Worst scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | threading | MKL (intel) | 0.01 | 6.86s | 6.43s (1.07x) | 7.41s (0.93x) | 9.28s (0.74x) | 9.94s (0.69x) | 10.27s (0.67x) | 8.56s (0.80x) | [c90ef7b6-8541-476a-976e-7addd754e437](results/regression_pipeline_tuning/20261224T135713_c90ef7b6-8541-476a-976e-7addd754e437.json) |
| #2 | gil | conda-forge | threading | MKL (tbb) | 0.01 | 7.29s | 6.76s (1.08x) | 7.67s (0.95x) | 9.17s (0.80x) | 10.08s (0.72x) | 9.58s (0.76x) | 8.95s (0.81x) | [35358399-0355-4ef5-8904-3e647d868c22](results/regression_pipeline_tuning/20261224T140020_35358399-0355-4ef5-8904-3e647d868c22.json) |
| #3 | gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.02 | 8.53s | 7.37s (1.16x) | 7.65s (1.11x) | 8.77s (0.97x) | 11.61s (0.73x) | 9.16s (0.93x) | 8.58s (0.99x) | [c1c6c5b4-59ca-49bc-9cea-d1a6668827c1](results/regression_pipeline_tuning/20261224T134643_c1c6c5b4-59ca-49bc-9cea-d1a6668827c1.json) |

<details>
<summary>Full results and GIL vs free-threading comparisons</summary>

#### All runs

| GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no-gil | conda-forge | loky | MKL (intel) | 0.06 | 7.71s | 4.68s (1.65x) | 2.83s (2.72x) | 1.99s (3.86x) | 1.60s (4.80x) | 1.54s (5.00x) | 2.01s (3.83x) | [2b3c4c6d-433d-4636-941c-1bddfb4bd7e9](results/regression_pipeline_tuning/20261224T135946_2b3c4c6d-433d-4636-941c-1bddfb4bd7e9.json) |
| no-gil | conda-forge | threading | MKL (intel) | 0.07 | 7.68s | 4.93s (1.56x) | 3.25s (2.36x) | 4.98s (1.54x) | 6.56s (1.17x) | interrupted | interrupted | [fca0d473-8f6c-42a8-a8fd-f61d865a1c13](results/regression_pipeline_tuning/20261224T135849_fca0d473-8f6c-42a8-a8fd-f61d865a1c13.json) |
| gil | conda-forge | loky | MKL (intel) | 0.06 | 6.83s | 4.19s (1.63x) | 2.60s (2.63x) | 1.77s (3.86x) | 1.40s (4.89x) | 1.34s (5.11x) | 1.67s (4.09x) | [577acb6d-92bc-4c9f-b53a-cfeb492dadda](results/regression_pipeline_tuning/20261224T135819_577acb6d-92bc-4c9f-b53a-cfeb492dadda.json) |
| gil | conda-forge | threading | MKL (intel) | 0.01 | 6.86s | 6.43s (1.07x) | 7.41s (0.93x) | 9.28s (0.74x) | 9.94s (0.69x) | 10.27s (0.67x) | 8.56s (0.80x) | [c90ef7b6-8541-476a-976e-7addd754e437](results/regression_pipeline_tuning/20261224T135713_c90ef7b6-8541-476a-976e-7addd754e437.json) |
| no-gil | conda-forge | loky | MKL (tbb) | 0.06 | 7.96s | 5.00s (1.59x) | 3.09s (2.58x) | 2.21s (3.61x) | 1.83s (4.35x) | 1.94s (4.10x) | 2.22s (3.58x) | [90ac5037-1082-4383-8482-1b1a1f28c06c](results/regression_pipeline_tuning/20261224T140259_90ac5037-1082-4383-8482-1b1a1f28c06c.json) |
| no-gil | conda-forge | threading | MKL (tbb) | 0.07 | 8.08s | 5.26s (1.53x) | 3.59s (2.25x) | 5.24s (1.54x) | 6.80s (1.19x) | interrupted | interrupted | [0df2d6b4-6138-4ad2-8bbd-ede3164e1cb8](results/regression_pipeline_tuning/20261224T140159_0df2d6b4-6138-4ad2-8bbd-ede3164e1cb8.json) |
| gil | conda-forge | loky | MKL (tbb) | 0.06 | 7.25s | 4.48s (1.62x) | 2.73s (2.65x) | 1.94s (3.73x) | 1.58s (4.58x) | 1.57s (4.61x) | 1.88s (3.85x) | [b2fda5d6-cff2-4727-8861-54930f3d2a09](results/regression_pipeline_tuning/20261224T140126_b2fda5d6-cff2-4727-8861-54930f3d2a09.json) |
| gil | conda-forge | threading | MKL (tbb) | 0.01 | 7.29s | 6.76s (1.08x) | 7.67s (0.95x) | 9.17s (0.80x) | 10.08s (0.72x) | 9.58s (0.76x) | 8.95s (0.81x) | [35358399-0355-4ef5-8904-3e647d868c22](results/regression_pipeline_tuning/20261224T140020_35358399-0355-4ef5-8904-3e647d868c22.json) |
| no-gil | conda-forge | loky | OpenBLAS (Cooperlake, openmp) | 0.08 | 9.90s | 6.09s (1.63x) | 3.62s (2.73x) | 2.55s (3.88x) | 1.93s (5.12x) | 1.73s (5.72x) | 2.05s (4.82x) | [72affdf2-8b5b-47ad-96fe-8f523fb6af77](results/regression_pipeline_tuning/20261224T135633_72affdf2-8b5b-47ad-96fe-8f523fb6af77.json) |
| no-gil | conda-forge | threading | OpenBLAS (Cooperlake, openmp) | 0.09 | 9.86s | 6.58s (1.50x) | 4.37s (2.26x) | 4.74s (2.08x) | 6.57s (1.50x) | interrupted | interrupted | [b7c8e639-3cac-431d-92ff-c083132144f3](results/regression_pipeline_tuning/20261224T135524_b7c8e639-3cac-431d-92ff-c083132144f3.json) |
| gil | conda-forge | loky | OpenBLAS (Cooperlake, openmp) | 0.08 | 8.78s | 5.44s (1.61x) | 3.22s (2.72x) | 2.13s (4.11x) | 1.76s (4.98x) | 1.54s (5.69x) | 1.74s (5.05x) | [a2720310-b278-4e73-9ae6-598be4fce326](results/regression_pipeline_tuning/20261224T135449_a2720310-b278-4e73-9ae6-598be4fce326.json) |
| gil | conda-forge | threading | OpenBLAS (Cooperlake, openmp) | 0.02 | 8.81s | 9.28s (0.95x) | 8.47s (1.04x) | 8.67s (1.02x) | 9.26s (0.95x) | 9.20s (0.96x) | 8.65s (1.02x) | [f726d76f-f9e8-4a28-9303-0041491b9c7c](results/regression_pipeline_tuning/20261224T135340_f726d76f-f9e8-4a28-9303-0041491b9c7c.json) |
| no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.08 | 10.23s | 5.94s (1.72x) | 3.60s (2.84x) | 2.20s (4.64x) | 1.76s (5.81x) | 1.62s (6.33x) | 1.98s (5.16x) | [a669f69f-0480-4f30-ada4-d8b7e0e93597](results/regression_pipeline_tuning/20261224T135301_a669f69f-0480-4f30-ada4-d8b7e0e93597.json) |
| no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.09 | 9.66s | 5.44s (1.78x) | 3.56s (2.72x) | 5.62s (1.72x) | 6.85s (1.41x) | interrupted | interrupted | [4fdd2b10-fbff-4ad2-b366-0b7d17c04161](results/regression_pipeline_tuning/20261224T135153_4fdd2b10-fbff-4ad2-b366-0b7d17c04161.json) |
| gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.08 | 8.94s | 5.15s (1.74x) | 2.96s (3.02x) | 2.11s (4.25x) | 1.59s (5.63x) | 1.49s (6.02x) | 1.70s (5.27x) | [b92ad885-681f-4583-a4e8-cd8e8e98050b](results/regression_pipeline_tuning/20261224T135119_b92ad885-681f-4583-a4e8-cd8e8e98050b.json) |
| gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.02 | 8.60s | 7.29s (1.18x) | 7.62s (1.13x) | 8.85s (0.97x) | 9.93s (0.87x) | 9.05s (0.95x) | 8.61s (1.00x) | [72e577a6-0eb7-44dd-87da-ba067f06ac71](results/regression_pipeline_tuning/20261224T135012_72e577a6-0eb7-44dd-87da-ba067f06ac71.json) |
| no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.08 | 9.85s | 6.00s (1.64x) | 3.39s (2.91x) | 2.27s (4.33x) | 1.72s (5.72x) | 1.61s (6.13x) | 1.99s (4.94x) | [21af39b0-2438-4ff7-906d-6d04bcc3eeb1](results/regression_pipeline_tuning/20261224T134933_21af39b0-2438-4ff7-906d-6d04bcc3eeb1.json) |
| no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.09 | 9.89s | 5.35s (1.85x) | 3.37s (2.93x) | 5.16s (1.92x) | 6.80s (1.45x) | interrupted | interrupted | [1d98161b-439f-430f-9b92-8fb296f2bf42](results/regression_pipeline_tuning/20261224T134826_1d98161b-439f-430f-9b92-8fb296f2bf42.json) |
| gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.08 | 8.32s | 4.98s (1.67x) | 3.20s (2.60x) | 2.00s (4.16x) | 1.51s (5.49x) | 1.51s (5.52x) | 1.67s (4.99x) | [a0a2c704-dc78-4696-a06f-d67d3c60057e](results/regression_pipeline_tuning/20261224T134752_a0a2c704-dc78-4696-a06f-d67d3c60057e.json) |
| gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.02 | 8.53s | 7.37s (1.16x) | 7.65s (1.11x) | 8.77s (0.97x) | 11.61s (0.73x) | 9.16s (0.93x) | 8.58s (0.99x) | [c1c6c5b4-59ca-49bc-9cea-d1a6668827c1](results/regression_pipeline_tuning/20261224T134643_c1c6c5b4-59ca-49bc-9cea-d1a6668827c1.json) |

#### GIL vs free-threading comparisons

| Stack / backend | GIL | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mkl / loky | gil | 0.06 | 6.83s | 4.19s (1.63x) | 2.60s (2.63x) | 1.77s (3.86x) | 1.40s (4.89x) | 1.34s (5.11x) | 1.67s (4.09x) |
| mkl / loky | no-gil | 0.06 | 7.71s | 4.68s (1.65x) | 2.83s (2.72x) | 1.99s (3.86x) | 1.60s (4.80x) | 1.54s (5.00x) | 2.01s (3.83x) |
| mkl / loky | verdict |  | gil 1.13x faster | gil 1.12x faster | gil 1.09x faster | gil 1.13x faster | gil 1.15x faster | gil 1.15x faster | gil 1.21x faster |
| mkl / threading | gil | 0.01 | 6.86s | 6.43s (1.07x) | 7.41s (0.93x) | 9.28s (0.74x) | 9.94s (0.69x) | 10.27s (0.67x) | 8.56s (0.80x) |
| mkl / threading | no-gil (failed) | 0.07 | 7.68s | 4.93s (1.56x) | 3.25s (2.36x) | 4.98s (1.54x) | 6.56s (1.17x) | interrupted | interrupted |
| mkl / threading | verdict |  | gil 1.12x faster | no-gil 1.31x faster | no-gil 2.28x faster | no-gil 1.86x faster | no-gil 1.52x faster | n/a | n/a |
| mkl-tbb / loky | gil | 0.06 | 7.25s | 4.48s (1.62x) | 2.73s (2.65x) | 1.94s (3.73x) | 1.58s (4.58x) | 1.57s (4.61x) | 1.88s (3.85x) |
| mkl-tbb / loky | no-gil | 0.06 | 7.96s | 5.00s (1.59x) | 3.09s (2.58x) | 2.21s (3.61x) | 1.83s (4.35x) | 1.94s (4.10x) | 2.22s (3.58x) |
| mkl-tbb / loky | verdict |  | gil 1.10x faster | gil 1.12x faster | gil 1.13x faster | gil 1.14x faster | gil 1.16x faster | gil 1.24x faster | gil 1.18x faster |
| mkl-tbb / threading | gil | 0.01 | 7.29s | 6.76s (1.08x) | 7.67s (0.95x) | 9.17s (0.80x) | 10.08s (0.72x) | 9.58s (0.76x) | 8.95s (0.81x) |
| mkl-tbb / threading | no-gil (failed) | 0.07 | 8.08s | 5.26s (1.53x) | 3.59s (2.25x) | 5.24s (1.54x) | 6.80s (1.19x) | interrupted | interrupted |
| mkl-tbb / threading | verdict |  | gil 1.11x faster | no-gil 1.28x faster | no-gil 2.14x faster | no-gil 1.75x faster | no-gil 1.48x faster | n/a | n/a |
| openblas-openmp / loky | gil | 0.08 | 8.78s | 5.44s (1.61x) | 3.22s (2.72x) | 2.13s (4.11x) | 1.76s (4.98x) | 1.54s (5.69x) | 1.74s (5.05x) |
| openblas-openmp / loky | no-gil | 0.08 | 9.90s | 6.09s (1.63x) | 3.62s (2.73x) | 2.55s (3.88x) | 1.93s (5.12x) | 1.73s (5.72x) | 2.05s (4.82x) |
| openblas-openmp / loky | verdict |  | gil 1.13x faster | gil 1.12x faster | gil 1.12x faster | gil 1.20x faster | gil 1.10x faster | gil 1.12x faster | gil 1.18x faster |
| openblas-openmp / threading | gil | 0.02 | 8.81s | 9.28s (0.95x) | 8.47s (1.04x) | 8.67s (1.02x) | 9.26s (0.95x) | 9.20s (0.96x) | 8.65s (1.02x) |
| openblas-openmp / threading | no-gil (failed) | 0.09 | 9.86s | 6.58s (1.50x) | 4.37s (2.26x) | 4.74s (2.08x) | 6.57s (1.50x) | interrupted | interrupted |
| openblas-openmp / threading | verdict |  | gil 1.12x faster | no-gil 1.41x faster | no-gil 1.94x faster | no-gil 1.83x faster | no-gil 1.41x faster | n/a | n/a |
| openblas-pthreads / loky | gil | 0.08 | 8.94s | 5.15s (1.74x) | 2.96s (3.02x) | 2.11s (4.25x) | 1.59s (5.63x) | 1.49s (6.02x) | 1.70s (5.27x) |
| openblas-pthreads / loky | no-gil | 0.08 | 10.23s | 5.94s (1.72x) | 3.60s (2.84x) | 2.20s (4.64x) | 1.76s (5.81x) | 1.62s (6.33x) | 1.98s (5.16x) |
| openblas-pthreads / loky | verdict |  | gil 1.14x faster | gil 1.15x faster | gil 1.21x faster | gil 1.05x faster | gil 1.11x faster | gil 1.09x faster | gil 1.17x faster |
| openblas-pthreads / threading | gil | 0.02 | 8.60s | 7.29s (1.18x) | 7.62s (1.13x) | 8.85s (0.97x) | 9.93s (0.87x) | 9.05s (0.95x) | 8.61s (1.00x) |
| openblas-pthreads / threading | no-gil (failed) | 0.09 | 9.66s | 5.44s (1.78x) | 3.56s (2.72x) | 5.62s (1.72x) | 6.85s (1.41x) | interrupted | interrupted |
| openblas-pthreads / threading | verdict |  | gil 1.12x faster | no-gil 1.34x faster | no-gil 2.14x faster | no-gil 1.57x faster | no-gil 1.45x faster | n/a | n/a |
| pypi / loky | gil | 0.08 | 8.32s | 4.98s (1.67x) | 3.20s (2.60x) | 2.00s (4.16x) | 1.51s (5.49x) | 1.51s (5.52x) | 1.67s (4.99x) |
| pypi / loky | no-gil | 0.08 | 9.85s | 6.00s (1.64x) | 3.39s (2.91x) | 2.27s (4.33x) | 1.72s (5.72x) | 1.61s (6.13x) | 1.99s (4.94x) |
| pypi / loky | verdict |  | gil 1.18x faster | gil 1.21x faster | gil 1.06x faster | gil 1.14x faster | gil 1.14x faster | gil 1.07x faster | gil 1.20x faster |
| pypi / threading | gil | 0.02 | 8.53s | 7.37s (1.16x) | 7.65s (1.11x) | 8.77s (0.97x) | 11.61s (0.73x) | 9.16s (0.93x) | 8.58s (0.99x) |
| pypi / threading | no-gil (failed) | 0.09 | 9.89s | 5.35s (1.85x) | 3.37s (2.93x) | 5.16s (1.92x) | 6.80s (1.45x) | interrupted | interrupted |
| pypi / threading | verdict |  | gil 1.16x faster | no-gil 1.38x faster | no-gil 2.27x faster | no-gil 1.70x faster | no-gil 1.71x faster | n/a | n/a |

##### Number of paired stacks where each variant is faster

| GIL | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| gil | 10 | 5 | 5 | 5 | 5 | 5 | 5 |
| no-gil | 0 | 5 | 5 | 5 | 5 | 0 | 0 |


</details>

#### Failed setups (excluded from rankings)

| GIL | Distribution | Joblib backend | Results file |
| --- | --- | --- | --- |
| no-gil | pypi | threading | [20261224T134826_1d98161b-439f-430f-9b92-8fb296f2bf42.json](results/regression_pipeline_tuning/20261224T134826_1d98161b-439f-430f-9b92-8fb296f2bf42.json) |
| no-gil | conda-forge | threading | [20261224T135153_4fdd2b10-fbff-4ad2-b366-0b7d17c04161.json](results/regression_pipeline_tuning/20261224T135153_4fdd2b10-fbff-4ad2-b366-0b7d17c04161.json) |
| no-gil | conda-forge | threading | [20261224T135524_b7c8e639-3cac-431d-92ff-c083132144f3.json](results/regression_pipeline_tuning/20261224T135524_b7c8e639-3cac-431d-92ff-c083132144f3.json) |
| no-gil | conda-forge | threading | [20261224T135849_fca0d473-8f6c-42a8-a8fd-f61d865a1c13.json](results/regression_pipeline_tuning/20261224T135849_fca0d473-8f6c-42a8-a8fd-f61d865a1c13.json) |
| no-gil | conda-forge | threading | [20261224T140159_0df2d6b4-6138-4ad2-8bbd-ede3164e1cb8.json](results/regression_pipeline_tuning/20261224T140159_0df2d6b4-6138-4ad2-8bbd-ede3164e1cb8.json) |

## HistGradientBoostingRegressor pipeline (OpenMP-heavy)

Loaded 8 result file(s) from `results/hgb_pipeline_tuning`.

### Intel(R) Xeon(R) 6975P-C (x86_64, 64 logical cores)

Runs: 8 total, 6 successful, 2 failed

#### Fastest (absolute duration at best n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.09 | 54.64s | 29.77s (1.84x) | 16.74s (3.26x) | 11.43s (4.78x) | 8.97s (6.09x) | 9.18s (5.95x) | 9.49s (5.75x) | [de4f773c-e5ea-4348-bdfb-e54f6c92e7ce](results/hgb_pipeline_tuning/20261224T141034_de4f773c-e5ea-4348-bdfb-e54f6c92e7ce.json) |
| #2 | gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.09 | 53.37s | 29.51s (1.81x) | 16.63s (3.21x) | 11.39s (4.69x) | 9.01s (5.92x) | 9.01s (5.93x) | 9.28s (5.75x) | [86d2eaac-dd00-401a-af9f-cff3f1f9d72d](results/hgb_pipeline_tuning/20261224T142646_86d2eaac-dd00-401a-af9f-cff3f1f9d72d.json) |
| #3 | no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.08 | 56.07s | 31.12s (1.80x) | 17.73s (3.16x) | 12.21s (4.59x) | 9.80s (5.72x) | 9.58s (5.85x) | 10.55s (5.32x) | [c6e94acf-8a8f-4792-8a6b-17775cd02644](results/hgb_pipeline_tuning/20261224T141729_c6e94acf-8a8f-4792-8a6b-17775cd02644.json) |

#### Slowest (absolute duration at best n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.01 | 52.96s | 46.71s (1.13x) | 47.90s (1.11x) | 52.09s (1.02x) | 55.79s (0.95x) | 62.21s (0.85x) | 63.88s (0.83x) | [4596af22-3c01-4b91-ad6a-3220d8fe5b67](results/hgb_pipeline_tuning/20261224T142013_4596af22-3c01-4b91-ad6a-3220d8fe5b67.json) |
| #2 | gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.01 | 53.75s | 46.68s (1.15x) | 46.87s (1.15x) | 52.20s (1.03x) | 56.01s (0.96x) | 63.94s (0.84x) | 67.46s (0.80x) | [ea920c2f-7019-4ba4-bab0-adb37b2347d2](results/hgb_pipeline_tuning/20261224T140356_ea920c2f-7019-4ba4-bab0-adb37b2347d2.json) |
| #3 | no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.08 | 55.57s | 31.17s (1.78x) | 17.40s (3.19x) | 12.26s (4.53x) | 9.64s (5.76x) | 9.93s (5.60x) | 10.61s (5.24x) | [261487b8-03e7-4dfe-adf7-820cc75178a7](results/hgb_pipeline_tuning/20261224T143341_261487b8-03e7-4dfe-adf7-820cc75178a7.json) |

#### Best scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.09 | 54.64s | 29.77s (1.84x) | 16.74s (3.26x) | 11.43s (4.78x) | 8.97s (6.09x) | 9.18s (5.95x) | 9.49s (5.75x) | [de4f773c-e5ea-4348-bdfb-e54f6c92e7ce](results/hgb_pipeline_tuning/20261224T141034_de4f773c-e5ea-4348-bdfb-e54f6c92e7ce.json) |
| #2 | gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.09 | 53.37s | 29.51s (1.81x) | 16.63s (3.21x) | 11.39s (4.69x) | 9.01s (5.92x) | 9.01s (5.93x) | 9.28s (5.75x) | [86d2eaac-dd00-401a-af9f-cff3f1f9d72d](results/hgb_pipeline_tuning/20261224T142646_86d2eaac-dd00-401a-af9f-cff3f1f9d72d.json) |
| #3 | no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.08 | 56.07s | 31.12s (1.80x) | 17.73s (3.16x) | 12.21s (4.59x) | 9.80s (5.72x) | 9.58s (5.85x) | 10.55s (5.32x) | [c6e94acf-8a8f-4792-8a6b-17775cd02644](results/hgb_pipeline_tuning/20261224T141729_c6e94acf-8a8f-4792-8a6b-17775cd02644.json) |

#### Worst scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.01 | 53.75s | 46.68s (1.15x) | 46.87s (1.15x) | 52.20s (1.03x) | 56.01s (0.96x) | 63.94s (0.84x) | 67.46s (0.80x) | [ea920c2f-7019-4ba4-bab0-adb37b2347d2](results/hgb_pipeline_tuning/20261224T140356_ea920c2f-7019-4ba4-bab0-adb37b2347d2.json) |
| #2 | gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.01 | 52.96s | 46.71s (1.13x) | 47.90s (1.11x) | 52.09s (1.02x) | 55.79s (0.95x) | 62.21s (0.85x) | 63.88s (0.83x) | [4596af22-3c01-4b91-ad6a-3220d8fe5b67](results/hgb_pipeline_tuning/20261224T142013_4596af22-3c01-4b91-ad6a-3220d8fe5b67.json) |
| #3 | no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.08 | 55.57s | 31.17s (1.78x) | 17.40s (3.19x) | 12.26s (4.53x) | 9.64s (5.76x) | 9.93s (5.60x) | 10.61s (5.24x) | [261487b8-03e7-4dfe-adf7-820cc75178a7](results/hgb_pipeline_tuning/20261224T143341_261487b8-03e7-4dfe-adf7-820cc75178a7.json) |

<details>
<summary>Full results and GIL vs free-threading comparisons</summary>

#### All runs

| GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.08 | 55.57s | 31.17s (1.78x) | 17.40s (3.19x) | 12.26s (4.53x) | 9.64s (5.76x) | 9.93s (5.60x) | 10.61s (5.24x) | [261487b8-03e7-4dfe-adf7-820cc75178a7](results/hgb_pipeline_tuning/20261224T143341_261487b8-03e7-4dfe-adf7-820cc75178a7.json) |
| no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.04 | 55.45s | 30.67s (1.81x) | 17.70s (3.13x) | 11.93s (4.65x) | 10.46s (5.30x) | 39.48s (1.40x) | interrupted | [aee623fb-bb66-4c43-a41f-df0115c0df95](results/hgb_pipeline_tuning/20261224T142920_aee623fb-bb66-4c43-a41f-df0115c0df95.json) |
| gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.09 | 53.37s | 29.51s (1.81x) | 16.63s (3.21x) | 11.39s (4.69x) | 9.01s (5.92x) | 9.01s (5.93x) | 9.28s (5.75x) | [86d2eaac-dd00-401a-af9f-cff3f1f9d72d](results/hgb_pipeline_tuning/20261224T142646_86d2eaac-dd00-401a-af9f-cff3f1f9d72d.json) |
| gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.01 | 52.96s | 46.71s (1.13x) | 47.90s (1.11x) | 52.09s (1.02x) | 55.79s (0.95x) | 62.21s (0.85x) | 63.88s (0.83x) | [4596af22-3c01-4b91-ad6a-3220d8fe5b67](results/hgb_pipeline_tuning/20261224T142013_4596af22-3c01-4b91-ad6a-3220d8fe5b67.json) |
| no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.08 | 56.07s | 31.12s (1.80x) | 17.73s (3.16x) | 12.21s (4.59x) | 9.80s (5.72x) | 9.58s (5.85x) | 10.55s (5.32x) | [c6e94acf-8a8f-4792-8a6b-17775cd02644](results/hgb_pipeline_tuning/20261224T141729_c6e94acf-8a8f-4792-8a6b-17775cd02644.json) |
| no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.05 | 55.50s | 31.01s (1.79x) | 17.74s (3.13x) | 12.22s (4.54x) | 10.36s (5.35x) | 36.49s (1.52x) | interrupted | [73662797-621c-44e0-b14e-0c50cf30de3f](results/hgb_pipeline_tuning/20261224T141310_73662797-621c-44e0-b14e-0c50cf30de3f.json) |
| gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.09 | 54.64s | 29.77s (1.84x) | 16.74s (3.26x) | 11.43s (4.78x) | 8.97s (6.09x) | 9.18s (5.95x) | 9.49s (5.75x) | [de4f773c-e5ea-4348-bdfb-e54f6c92e7ce](results/hgb_pipeline_tuning/20261224T141034_de4f773c-e5ea-4348-bdfb-e54f6c92e7ce.json) |
| gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.01 | 53.75s | 46.68s (1.15x) | 46.87s (1.15x) | 52.20s (1.03x) | 56.01s (0.96x) | 63.94s (0.84x) | 67.46s (0.80x) | [ea920c2f-7019-4ba4-bab0-adb37b2347d2](results/hgb_pipeline_tuning/20261224T140356_ea920c2f-7019-4ba4-bab0-adb37b2347d2.json) |

#### GIL vs free-threading comparisons

| Stack / backend | GIL | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| openblas-pthreads / loky | gil | 0.09 | 53.37s | 29.51s (1.81x) | 16.63s (3.21x) | 11.39s (4.69x) | 9.01s (5.92x) | 9.01s (5.93x) | 9.28s (5.75x) |
| openblas-pthreads / loky | no-gil | 0.08 | 55.57s | 31.17s (1.78x) | 17.40s (3.19x) | 12.26s (4.53x) | 9.64s (5.76x) | 9.93s (5.60x) | 10.61s (5.24x) |
| openblas-pthreads / loky | verdict |  | gil 1.04x faster | gil 1.06x faster | gil 1.05x faster | gil 1.08x faster | gil 1.07x faster | gil 1.10x faster | gil 1.14x faster |
| openblas-pthreads / threading | gil | 0.01 | 52.96s | 46.71s (1.13x) | 47.90s (1.11x) | 52.09s (1.02x) | 55.79s (0.95x) | 62.21s (0.85x) | 63.88s (0.83x) |
| openblas-pthreads / threading | no-gil (failed) | 0.04 | 55.45s | 30.67s (1.81x) | 17.70s (3.13x) | 11.93s (4.65x) | 10.46s (5.30x) | 39.48s (1.40x) | interrupted |
| openblas-pthreads / threading | verdict |  | gil 1.05x faster | no-gil 1.52x faster | no-gil 2.71x faster | no-gil 4.37x faster | no-gil 5.33x faster | no-gil 1.58x faster | n/a |
| pypi / loky | gil | 0.09 | 54.64s | 29.77s (1.84x) | 16.74s (3.26x) | 11.43s (4.78x) | 8.97s (6.09x) | 9.18s (5.95x) | 9.49s (5.75x) |
| pypi / loky | no-gil | 0.08 | 56.07s | 31.12s (1.80x) | 17.73s (3.16x) | 12.21s (4.59x) | 9.80s (5.72x) | 9.58s (5.85x) | 10.55s (5.32x) |
| pypi / loky | verdict |  | gil 1.03x faster | gil 1.05x faster | gil 1.06x faster | gil 1.07x faster | gil 1.09x faster | gil 1.04x faster | gil 1.11x faster |
| pypi / threading | gil | 0.01 | 53.75s | 46.68s (1.15x) | 46.87s (1.15x) | 52.20s (1.03x) | 56.01s (0.96x) | 63.94s (0.84x) | 67.46s (0.80x) |
| pypi / threading | no-gil (failed) | 0.05 | 55.50s | 31.01s (1.79x) | 17.74s (3.13x) | 12.22s (4.54x) | 10.36s (5.35x) | 36.49s (1.52x) | interrupted |
| pypi / threading | verdict |  | gil 1.03x faster | no-gil 1.51x faster | no-gil 2.64x faster | no-gil 4.27x faster | no-gil 5.40x faster | no-gil 1.75x faster | n/a |

##### Number of paired stacks where each variant is faster

| GIL | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | `n_jobs=64` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| gil | 4 | 2 | 2 | 2 | 2 | 2 | 2 |
| no-gil | 0 | 2 | 2 | 2 | 2 | 2 | 0 |


</details>

#### Failed setups (excluded from rankings)

| GIL | Distribution | Joblib backend | Results file |
| --- | --- | --- | --- |
| no-gil | pypi | threading | [20261224T141310_73662797-621c-44e0-b14e-0c50cf30de3f.json](results/hgb_pipeline_tuning/20261224T141310_73662797-621c-44e0-b14e-0c50cf30de3f.json) |
| no-gil | conda-forge | threading | [20261224T142920_aee623fb-bb66-4c43-a41f-df0115c0df95.json](results/hgb_pipeline_tuning/20261224T142920_aee623fb-bb66-4c43-a41f-df0115c0df95.json) |

