# Pipeline tuning results

Speedups (in parentheses) are relative to `n_jobs=1`. The parallel efficiency is the speedup at the largest measured `n_jobs` divided by that `n_jobs`.

## Nystroem + RidgeCV pipeline (BLAS-heavy)

Loaded 40 result file(s) from `results/regression_pipeline_tuning`.

### Intel(R) Xeon(R) 6975P-C (x86_64, 64 logical cores)

Runs: 20 total, 20 successful, 0 failed

#### Fastest (absolute duration at best n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | loky | MKL (intel) | 0.17 | 7.27s | 4.67s (1.56x) | 2.77s (2.63x) | 1.88s (3.88x) | 1.43s (5.08x) | 1.32s (5.52x) | [b6c308b5-b1a1-44aa-9cb8-8e6efa1c90ca](results/regression_pipeline_tuning/20261224T105528_b6c308b5-b1a1-44aa-9cb8-8e6efa1c90ca.json) |
| #2 | gil | conda-forge | loky | OpenBLAS (Cooperlake, openmp) | 0.19 | 9.00s | 6.41s (1.40x) | 3.33s (2.70x) | 2.28s (3.95x) | 1.69s (5.33x) | 1.51s (5.95x) | [ec5901e7-46e4-44a4-9d1d-adb435a04fd5](results/regression_pipeline_tuning/20261224T105234_ec5901e7-46e4-44a4-9d1d-adb435a04fd5.json) |
| #3 | no-gil | conda-forge | loky | MKL (intel) | 0.16 | 7.89s | 5.12s (1.54x) | 3.11s (2.54x) | 2.16s (3.66x) | 1.64s (4.81x) | 1.53s (5.15x) | [22288543-8c67-450b-be7c-86ae1a4b5d6e](results/regression_pipeline_tuning/20261224T105804_22288543-8c67-450b-be7c-86ae1a4b5d6e.json) |

#### Slowest (absolute duration at best n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | threading | OpenBLAS (Cooperlake, openmp) | 0.03 | 9.26s | 9.38s (0.99x) | 8.81s (1.05x) | 9.17s (1.01x) | 9.65s (0.96x) | 9.38s (0.99x) | [312c963c-e5cc-42dc-a074-925364afe32e](results/regression_pipeline_tuning/20261224T105137_312c963c-e5cc-42dc-a074-925364afe32e.json) |
| #2 | gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.03 | 9.11s | 7.84s (1.16x) | 8.25s (1.10x) | 8.92s (1.02x) | 8.85s (1.03x) | 9.38s (0.97x) | [d2a2aae6-a45b-4bde-a06d-71988ba92f17](results/regression_pipeline_tuning/20261224T104806_d2a2aae6-a45b-4bde-a06d-71988ba92f17.json) |
| #3 | gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.03 | 8.75s | 7.66s (1.14x) | 8.11s (1.08x) | 9.24s (0.95x) | 9.65s (0.91x) | 9.53s (0.92x) | [6a6c8885-9d7b-48c1-9202-24d616e4da28](results/regression_pipeline_tuning/20261224T104410_6a6c8885-9d7b-48c1-9202-24d616e4da28.json) |

#### Best scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | loky | OpenBLAS (Cooperlake, openmp) | 0.19 | 9.00s | 6.41s (1.40x) | 3.33s (2.70x) | 2.28s (3.95x) | 1.69s (5.33x) | 1.51s (5.95x) | [ec5901e7-46e4-44a4-9d1d-adb435a04fd5](results/regression_pipeline_tuning/20261224T105234_ec5901e7-46e4-44a4-9d1d-adb435a04fd5.json) |
| #2 | gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.18 | 9.01s | 5.94s (1.52x) | 3.50s (2.58x) | 2.24s (4.03x) | 1.70s (5.30x) | 1.54s (5.83x) | [f3063ac4-95e9-495e-8ebc-ed29c5c1012f](results/regression_pipeline_tuning/20261224T104900_f3063ac4-95e9-495e-8ebc-ed29c5c1012f.json) |
| #3 | no-gil | conda-forge | loky | OpenBLAS (Cooperlake, openmp) | 0.18 | 9.69s | 6.76s (1.43x) | 3.83s (2.53x) | 2.70s (3.59x) | 1.88s (5.16x) | 1.72s (5.64x) | [b0720c6a-4c36-4e51-870c-bd97fbd125fd](results/regression_pipeline_tuning/20261224T105404_b0720c6a-4c36-4e51-870c-bd97fbd125fd.json) |

#### Worst scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | MKL (intel) | 0.00 | 7.98s | 4.80s (1.66x) | 2.87s (2.78x) | 1.81s (4.40x) | 2.71s (2.94x) | 110.76s (0.07x) | [452e5473-d75f-4bcd-b5e1-c92279a00923](results/regression_pipeline_tuning/20261224T105552_452e5473-d75f-4bcd-b5e1-c92279a00923.json) |
| #2 | no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.00 | 10.20s | 5.29s (1.93x) | 2.99s (3.41x) | 1.96s (5.19x) | 2.84s (3.59x) | 90.46s (0.11x) | [0a2b4c1e-e4dd-4ee6-a9d3-abf7535594dd](results/regression_pipeline_tuning/20261224T104535_0a2b4c1e-e4dd-4ee6-a9d3-abf7535594dd.json) |
| #3 | no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.00 | 9.82s | 5.26s (1.87x) | 2.91s (3.37x) | 1.96s (5.01x) | 2.65s (3.70x) | 72.84s (0.13x) | [f24be4ff-7086-4853-bcda-059a2ae5d708](results/regression_pipeline_tuning/20261224T104928_f24be4ff-7086-4853-bcda-059a2ae5d708.json) |

<details>
<summary>Full results and GIL vs free-threading comparisons</summary>

#### All runs

| GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no-gil | conda-forge | loky | MKL (intel) | 0.16 | 7.89s | 5.12s (1.54x) | 3.11s (2.54x) | 2.16s (3.66x) | 1.64s (4.81x) | 1.53s (5.15x) | [22288543-8c67-450b-be7c-86ae1a4b5d6e](results/regression_pipeline_tuning/20261224T105804_22288543-8c67-450b-be7c-86ae1a4b5d6e.json) |
| no-gil | conda-forge | threading | MKL (intel) | 0.00 | 7.98s | 4.80s (1.66x) | 2.87s (2.78x) | 1.81s (4.40x) | 2.71s (2.94x) | 110.76s (0.07x) | [452e5473-d75f-4bcd-b5e1-c92279a00923](results/regression_pipeline_tuning/20261224T105552_452e5473-d75f-4bcd-b5e1-c92279a00923.json) |
| gil | conda-forge | loky | MKL (intel) | 0.17 | 7.27s | 4.67s (1.56x) | 2.77s (2.63x) | 1.88s (3.88x) | 1.43s (5.08x) | 1.32s (5.52x) | [b6c308b5-b1a1-44aa-9cb8-8e6efa1c90ca](results/regression_pipeline_tuning/20261224T105528_b6c308b5-b1a1-44aa-9cb8-8e6efa1c90ca.json) |
| gil | conda-forge | threading | MKL (intel) | 0.02 | 7.31s | 7.00s (1.04x) | 8.17s (0.89x) | 8.92s (0.82x) | 9.86s (0.74x) | 9.47s (0.77x) | [665caf27-027a-4359-bb38-b1dc7de76bc0](results/regression_pipeline_tuning/20261224T105437_665caf27-027a-4359-bb38-b1dc7de76bc0.json) |
| no-gil | conda-forge | loky | MKL (tbb) | 0.14 | 8.28s | 5.55s (1.49x) | 3.35s (2.47x) | 2.25s (3.68x) | 1.90s (4.36x) | 1.90s (4.35x) | [f0b2b2c6-57cd-4ede-b9b7-a5806ccda950](results/regression_pipeline_tuning/20261224T110025_f0b2b2c6-57cd-4ede-b9b7-a5806ccda950.json) |
| no-gil | conda-forge | threading | MKL (tbb) | 0.02 | 8.39s | 5.17s (1.62x) | 3.10s (2.71x) | 2.00s (4.19x) | 2.22s (3.77x) | 13.27s (0.63x) | [59e1f9b4-1b94-42db-805e-3201d7a76574](results/regression_pipeline_tuning/20261224T105950_59e1f9b4-1b94-42db-805e-3201d7a76574.json) |
| gil | conda-forge | loky | MKL (tbb) | 0.15 | 7.64s | 4.94s (1.55x) | 2.95s (2.59x) | 2.07s (3.69x) | 1.64s (4.65x) | 1.62s (4.70x) | [a2307fd0-23e6-4cf9-8a50-7a12fe80b805](results/regression_pipeline_tuning/20261224T105925_a2307fd0-23e6-4cf9-8a50-7a12fe80b805.json) |
| gil | conda-forge | threading | MKL (tbb) | 0.02 | 7.70s | 7.15s (1.08x) | 8.36s (0.92x) | 9.71s (0.79x) | 10.57s (0.73x) | 10.03s (0.77x) | [d00b0255-8835-4eb3-9338-0cfa6f45fffd](results/regression_pipeline_tuning/20261224T105830_d00b0255-8835-4eb3-9338-0cfa6f45fffd.json) |
| no-gil | conda-forge | loky | OpenBLAS (Cooperlake, openmp) | 0.18 | 9.69s | 6.76s (1.43x) | 3.83s (2.53x) | 2.70s (3.59x) | 1.88s (5.16x) | 1.72s (5.64x) | [b0720c6a-4c36-4e51-870c-bd97fbd125fd](results/regression_pipeline_tuning/20261224T105404_b0720c6a-4c36-4e51-870c-bd97fbd125fd.json) |
| no-gil | conda-forge | threading | OpenBLAS (Cooperlake, openmp) | 0.01 | 9.95s | 6.35s (1.57x) | 3.69s (2.70x) | 2.46s (4.05x) | 2.03s (4.91x) | 36.42s (0.27x) | [4ab24b56-5712-409c-89ef-0d21e15a4bca](results/regression_pipeline_tuning/20261224T105302_4ab24b56-5712-409c-89ef-0d21e15a4bca.json) |
| gil | conda-forge | loky | OpenBLAS (Cooperlake, openmp) | 0.19 | 9.00s | 6.41s (1.40x) | 3.33s (2.70x) | 2.28s (3.95x) | 1.69s (5.33x) | 1.51s (5.95x) | [ec5901e7-46e4-44a4-9d1d-adb435a04fd5](results/regression_pipeline_tuning/20261224T105234_ec5901e7-46e4-44a4-9d1d-adb435a04fd5.json) |
| gil | conda-forge | threading | OpenBLAS (Cooperlake, openmp) | 0.03 | 9.26s | 9.38s (0.99x) | 8.81s (1.05x) | 9.17s (1.01x) | 9.65s (0.96x) | 9.38s (0.99x) | [312c963c-e5cc-42dc-a074-925364afe32e](results/regression_pipeline_tuning/20261224T105137_312c963c-e5cc-42dc-a074-925364afe32e.json) |
| no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.17 | 9.64s | 7.12s (1.35x) | 3.92s (2.46x) | 2.58s (3.74x) | 1.97s (4.89x) | 1.76s (5.49x) | [a87b1de7-b30d-4cb7-ac2b-b5be93056d52](results/regression_pipeline_tuning/20261224T105105_a87b1de7-b30d-4cb7-ac2b-b5be93056d52.json) |
| no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.00 | 9.82s | 5.26s (1.87x) | 2.91s (3.37x) | 1.96s (5.01x) | 2.65s (3.70x) | 72.84s (0.13x) | [f24be4ff-7086-4853-bcda-059a2ae5d708](results/regression_pipeline_tuning/20261224T104928_f24be4ff-7086-4853-bcda-059a2ae5d708.json) |
| gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.18 | 9.01s | 5.94s (1.52x) | 3.50s (2.58x) | 2.24s (4.03x) | 1.70s (5.30x) | 1.54s (5.83x) | [f3063ac4-95e9-495e-8ebc-ed29c5c1012f](results/regression_pipeline_tuning/20261224T104900_f3063ac4-95e9-495e-8ebc-ed29c5c1012f.json) |
| gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.03 | 9.11s | 7.84s (1.16x) | 8.25s (1.10x) | 8.92s (1.02x) | 8.85s (1.03x) | 9.38s (0.97x) | [d2a2aae6-a45b-4bde-a06d-71988ba92f17](results/regression_pipeline_tuning/20261224T104806_d2a2aae6-a45b-4bde-a06d-71988ba92f17.json) |
| no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.17 | 9.71s | 6.61s (1.47x) | 4.11s (2.36x) | 2.58s (3.77x) | 1.89s (5.14x) | 1.75s (5.56x) | [bc0bdb9f-05a4-4940-96ac-ffdbbf1939b8](results/regression_pipeline_tuning/20261224T104730_bc0bdb9f-05a4-4940-96ac-ffdbbf1939b8.json) |
| no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.00 | 10.20s | 5.29s (1.93x) | 2.99s (3.41x) | 1.96s (5.19x) | 2.84s (3.59x) | 90.46s (0.11x) | [0a2b4c1e-e4dd-4ee6-a9d3-abf7535594dd](results/regression_pipeline_tuning/20261224T104535_0a2b4c1e-e4dd-4ee6-a9d3-abf7535594dd.json) |
| gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.18 | 8.63s | 5.96s (1.45x) | 3.44s (2.51x) | 2.21s (3.91x) | 1.67s (5.18x) | 1.53s (5.63x) | [b3f04bcc-9ad4-484f-9df2-66edf0c16ab8](results/regression_pipeline_tuning/20261224T104504_b3f04bcc-9ad4-484f-9df2-66edf0c16ab8.json) |
| gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.03 | 8.75s | 7.66s (1.14x) | 8.11s (1.08x) | 9.24s (0.95x) | 9.65s (0.91x) | 9.53s (0.92x) | [6a6c8885-9d7b-48c1-9202-24d616e4da28](results/regression_pipeline_tuning/20261224T104410_6a6c8885-9d7b-48c1-9202-24d616e4da28.json) |

#### GIL vs free-threading comparisons

| Stack / backend | GIL | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mkl / loky | gil | 0.17 | 7.27s | 4.67s (1.56x) | 2.77s (2.63x) | 1.88s (3.88x) | 1.43s (5.08x) | 1.32s (5.52x) |
| mkl / loky | no-gil | 0.16 | 7.89s | 5.12s (1.54x) | 3.11s (2.54x) | 2.16s (3.66x) | 1.64s (4.81x) | 1.53s (5.15x) |
| mkl / loky | verdict |  | gil 1.08x faster | gil 1.10x faster | gil 1.12x faster | gil 1.15x faster | gil 1.14x faster | gil 1.16x faster |
| mkl / threading | gil | 0.02 | 7.31s | 7.00s (1.04x) | 8.17s (0.89x) | 8.92s (0.82x) | 9.86s (0.74x) | 9.47s (0.77x) |
| mkl / threading | no-gil | 0.00 | 7.98s | 4.80s (1.66x) | 2.87s (2.78x) | 1.81s (4.40x) | 2.71s (2.94x) | 110.76s (0.07x) |
| mkl / threading | verdict |  | gil 1.09x faster | no-gil 1.46x faster | no-gil 2.85x faster | no-gil 4.92x faster | no-gil 3.63x faster | gil 11.70x faster |
| mkl-tbb / loky | gil | 0.15 | 7.64s | 4.94s (1.55x) | 2.95s (2.59x) | 2.07s (3.69x) | 1.64s (4.65x) | 1.62s (4.70x) |
| mkl-tbb / loky | no-gil | 0.14 | 8.28s | 5.55s (1.49x) | 3.35s (2.47x) | 2.25s (3.68x) | 1.90s (4.36x) | 1.90s (4.35x) |
| mkl-tbb / loky | verdict |  | gil 1.08x faster | gil 1.12x faster | gil 1.14x faster | gil 1.09x faster | gil 1.16x faster | gil 1.17x faster |
| mkl-tbb / threading | gil | 0.02 | 7.70s | 7.15s (1.08x) | 8.36s (0.92x) | 9.71s (0.79x) | 10.57s (0.73x) | 10.03s (0.77x) |
| mkl-tbb / threading | no-gil | 0.02 | 8.39s | 5.17s (1.62x) | 3.10s (2.71x) | 2.00s (4.19x) | 2.22s (3.77x) | 13.27s (0.63x) |
| mkl-tbb / threading | verdict |  | gil 1.09x faster | no-gil 1.38x faster | no-gil 2.70x faster | no-gil 4.85x faster | no-gil 4.76x faster | gil 1.32x faster |
| openblas-openmp / loky | gil | 0.19 | 9.00s | 6.41s (1.40x) | 3.33s (2.70x) | 2.28s (3.95x) | 1.69s (5.33x) | 1.51s (5.95x) |
| openblas-openmp / loky | no-gil | 0.18 | 9.69s | 6.76s (1.43x) | 3.83s (2.53x) | 2.70s (3.59x) | 1.88s (5.16x) | 1.72s (5.64x) |
| openblas-openmp / loky | verdict |  | gil 1.08x faster | gil 1.06x faster | gil 1.15x faster | gil 1.19x faster | gil 1.11x faster | gil 1.14x faster |
| openblas-openmp / threading | gil | 0.03 | 9.26s | 9.38s (0.99x) | 8.81s (1.05x) | 9.17s (1.01x) | 9.65s (0.96x) | 9.38s (0.99x) |
| openblas-openmp / threading | no-gil | 0.01 | 9.95s | 6.35s (1.57x) | 3.69s (2.70x) | 2.46s (4.05x) | 2.03s (4.91x) | 36.42s (0.27x) |
| openblas-openmp / threading | verdict |  | gil 1.07x faster | no-gil 1.48x faster | no-gil 2.39x faster | no-gil 3.73x faster | no-gil 4.76x faster | gil 3.88x faster |
| openblas-pthreads / loky | gil | 0.18 | 9.01s | 5.94s (1.52x) | 3.50s (2.58x) | 2.24s (4.03x) | 1.70s (5.30x) | 1.54s (5.83x) |
| openblas-pthreads / loky | no-gil | 0.17 | 9.64s | 7.12s (1.35x) | 3.92s (2.46x) | 2.58s (3.74x) | 1.97s (4.89x) | 1.76s (5.49x) |
| openblas-pthreads / loky | verdict |  | gil 1.07x faster | gil 1.20x faster | gil 1.12x faster | gil 1.15x faster | gil 1.16x faster | gil 1.14x faster |
| openblas-pthreads / threading | gil | 0.03 | 9.11s | 7.84s (1.16x) | 8.25s (1.10x) | 8.92s (1.02x) | 8.85s (1.03x) | 9.38s (0.97x) |
| openblas-pthreads / threading | no-gil | 0.00 | 9.82s | 5.26s (1.87x) | 2.91s (3.37x) | 1.96s (5.01x) | 2.65s (3.70x) | 72.84s (0.13x) |
| openblas-pthreads / threading | verdict |  | gil 1.08x faster | no-gil 1.49x faster | no-gil 2.83x faster | no-gil 4.55x faster | no-gil 3.34x faster | gil 7.76x faster |
| pypi / loky | gil | 0.18 | 8.63s | 5.96s (1.45x) | 3.44s (2.51x) | 2.21s (3.91x) | 1.67s (5.18x) | 1.53s (5.63x) |
| pypi / loky | no-gil | 0.17 | 9.71s | 6.61s (1.47x) | 4.11s (2.36x) | 2.58s (3.77x) | 1.89s (5.14x) | 1.75s (5.56x) |
| pypi / loky | verdict |  | gil 1.13x faster | gil 1.11x faster | gil 1.19x faster | gil 1.17x faster | gil 1.14x faster | gil 1.14x faster |
| pypi / threading | gil | 0.03 | 8.75s | 7.66s (1.14x) | 8.11s (1.08x) | 9.24s (0.95x) | 9.65s (0.91x) | 9.53s (0.92x) |
| pypi / threading | no-gil | 0.00 | 10.20s | 5.29s (1.93x) | 2.99s (3.41x) | 1.96s (5.19x) | 2.84s (3.59x) | 90.46s (0.11x) |
| pypi / threading | verdict |  | gil 1.17x faster | no-gil 1.45x faster | no-gil 2.72x faster | no-gil 4.71x faster | no-gil 3.40x faster | gil 9.49x faster |

##### Number of paired stacks where each variant is faster

| GIL | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` |
| --- | --- | --- | --- | --- | --- | --- |
| gil | 10 | 5 | 5 | 5 | 5 | 10 |
| no-gil | 0 | 5 | 5 | 5 | 5 | 0 |


</details>

### Intel(R) Xeon(R) Processor (x86_64, 4 logical cores)

Runs: 20 total, 20 successful, 0 failed

#### Fastest (absolute duration at best n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | MKL (intel) | 0.66 | 10.26s | 6.46s (1.59x) | 3.91s (2.62x) | [0a03138a-5767-4568-b186-4769b0b9bc88](results/regression_pipeline_tuning/20261224T083621_0a03138a-5767-4568-b186-4769b0b9bc88.json) |
| #2 | gil | conda-forge | loky | MKL (intel) | 0.59 | 9.60s | 6.61s (1.45x) | 4.05s (2.37x) | [17b8f002-8553-4e17-938d-457d13162dee](results/regression_pipeline_tuning/20261224T083558_17b8f002-8553-4e17-938d-457d13162dee.json) |
| #3 | no-gil | conda-forge | threading | MKL (tbb) | 0.65 | 10.60s | 6.57s (1.61x) | 4.06s (2.61x) | [4ab7762e-42c8-472e-8830-644d3de972f3](results/regression_pipeline_tuning/20261224T083800_4ab7762e-42c8-472e-8830-644d3de972f3.json) |

#### Slowest (absolute duration at best n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.28 | 10.14s | 9.35s (1.09x) | 9.16s (1.11x) | [213bcd4e-a109-478d-8b13-17c16cb4f197](results/regression_pipeline_tuning/20261224T083024_213bcd4e-a109-478d-8b13-17c16cb4f197.json) |
| #2 | gil | conda-forge | threading | OpenBLAS (Cooperlake, openmp) | 0.27 | 10.00s | 9.34s (1.07x) | 9.15s (1.09x) | [dbff799f-0708-495d-9963-a6e1996cbe2d](results/regression_pipeline_tuning/20261224T083348_dbff799f-0708-495d-9963-a6e1996cbe2d.json) |
| #3 | gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.28 | 10.02s | 9.32s (1.08x) | 9.03s (1.11x) | [c4bb3a48-6f97-48c8-b38d-d01d622ca1f0](results/regression_pipeline_tuning/20261224T083206_c4bb3a48-6f97-48c8-b38d-d01d622ca1f0.json) |

#### Best scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | OpenBLAS (Cooperlake, openmp) | 0.66 | 10.72s | 6.83s (1.57x) | 4.08s (2.63x) | [6c467da0-02c1-4d29-8275-3ce1653fa78a](results/regression_pipeline_tuning/20261224T083441_6c467da0-02c1-4d29-8275-3ce1653fa78a.json) |
| #2 | no-gil | conda-forge | threading | MKL (intel) | 0.66 | 10.26s | 6.46s (1.59x) | 3.91s (2.62x) | [0a03138a-5767-4568-b186-4769b0b9bc88](results/regression_pipeline_tuning/20261224T083621_0a03138a-5767-4568-b186-4769b0b9bc88.json) |
| #3 | no-gil | conda-forge | threading | MKL (tbb) | 0.65 | 10.60s | 6.57s (1.61x) | 4.06s (2.61x) | [4ab7762e-42c8-472e-8830-644d3de972f3](results/regression_pipeline_tuning/20261224T083800_4ab7762e-42c8-472e-8830-644d3de972f3.json) |

#### Worst scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | threading | MKL (tbb) | 0.26 | 9.46s | 8.78s (1.08x) | 9.20s (1.03x) | [277915bf-15eb-428c-a3e7-d155727e3ef6](results/regression_pipeline_tuning/20261224T083708_277915bf-15eb-428c-a3e7-d155727e3ef6.json) |
| #2 | gil | conda-forge | threading | MKL (intel) | 0.27 | 9.73s | 8.91s (1.09x) | 9.03s (1.08x) | [81d9c46c-a0a6-46e8-bc91-4c89439db35e](results/regression_pipeline_tuning/20261224T083530_81d9c46c-a0a6-46e8-bc91-4c89439db35e.json) |
| #3 | gil | conda-forge | threading | OpenBLAS (Cooperlake, openmp) | 0.27 | 10.00s | 9.34s (1.07x) | 9.15s (1.09x) | [dbff799f-0708-495d-9963-a6e1996cbe2d](results/regression_pipeline_tuning/20261224T083348_dbff799f-0708-495d-9963-a6e1996cbe2d.json) |

<details>
<summary>Full results and GIL vs free-threading comparisons</summary>

#### All runs

| GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no-gil | conda-forge | loky | MKL (intel) | 0.58 | 10.42s | 7.61s (1.37x) | 4.51s (2.31x) | [22e0db03-4ac4-48b2-895d-f040c1623499](results/regression_pipeline_tuning/20261224T083643_22e0db03-4ac4-48b2-895d-f040c1623499.json) |
| no-gil | conda-forge | threading | MKL (intel) | 0.66 | 10.26s | 6.46s (1.59x) | 3.91s (2.62x) | [0a03138a-5767-4568-b186-4769b0b9bc88](results/regression_pipeline_tuning/20261224T083621_0a03138a-5767-4568-b186-4769b0b9bc88.json) |
| gil | conda-forge | loky | MKL (intel) | 0.59 | 9.60s | 6.61s (1.45x) | 4.05s (2.37x) | [17b8f002-8553-4e17-938d-457d13162dee](results/regression_pipeline_tuning/20261224T083558_17b8f002-8553-4e17-938d-457d13162dee.json) |
| gil | conda-forge | threading | MKL (intel) | 0.27 | 9.73s | 8.91s (1.09x) | 9.03s (1.08x) | [81d9c46c-a0a6-46e8-bc91-4c89439db35e](results/regression_pipeline_tuning/20261224T083530_81d9c46c-a0a6-46e8-bc91-4c89439db35e.json) |
| no-gil | conda-forge | loky | MKL (tbb) | 0.56 | 10.42s | 7.27s (1.43x) | 4.68s (2.23x) | [dd4c728c-c49e-42b3-9190-32bfaa502ba0](results/regression_pipeline_tuning/20261224T083822_dd4c728c-c49e-42b3-9190-32bfaa502ba0.json) |
| no-gil | conda-forge | threading | MKL (tbb) | 0.65 | 10.60s | 6.57s (1.61x) | 4.06s (2.61x) | [4ab7762e-42c8-472e-8830-644d3de972f3](results/regression_pipeline_tuning/20261224T083800_4ab7762e-42c8-472e-8830-644d3de972f3.json) |
| gil | conda-forge | loky | MKL (tbb) | 0.58 | 9.55s | 6.55s (1.46x) | 4.11s (2.32x) | [433003b3-3dcc-41e4-8526-2554db8da510](results/regression_pipeline_tuning/20261224T083737_433003b3-3dcc-41e4-8526-2554db8da510.json) |
| gil | conda-forge | threading | MKL (tbb) | 0.26 | 9.46s | 8.78s (1.08x) | 9.20s (1.03x) | [277915bf-15eb-428c-a3e7-d155727e3ef6](results/regression_pipeline_tuning/20261224T083708_277915bf-15eb-428c-a3e7-d155727e3ef6.json) |
| no-gil | conda-forge | loky | OpenBLAS (Cooperlake, openmp) | 0.58 | 10.88s | 7.58s (1.44x) | 4.67s (2.33x) | [2f799f35-0e5d-46fc-a402-f6e3a09ee603](results/regression_pipeline_tuning/20261224T083504_2f799f35-0e5d-46fc-a402-f6e3a09ee603.json) |
| no-gil | conda-forge | threading | OpenBLAS (Cooperlake, openmp) | 0.66 | 10.72s | 6.83s (1.57x) | 4.08s (2.63x) | [6c467da0-02c1-4d29-8275-3ce1653fa78a](results/regression_pipeline_tuning/20261224T083441_6c467da0-02c1-4d29-8275-3ce1653fa78a.json) |
| gil | conda-forge | loky | OpenBLAS (Cooperlake, openmp) | 0.60 | 10.03s | 6.90s (1.46x) | 4.16s (2.41x) | [d2282243-1b31-428a-b333-aa6ffa2aaa67](results/regression_pipeline_tuning/20261224T083417_d2282243-1b31-428a-b333-aa6ffa2aaa67.json) |
| gil | conda-forge | threading | OpenBLAS (Cooperlake, openmp) | 0.27 | 10.00s | 9.34s (1.07x) | 9.15s (1.09x) | [dbff799f-0708-495d-9963-a6e1996cbe2d](results/regression_pipeline_tuning/20261224T083348_dbff799f-0708-495d-9963-a6e1996cbe2d.json) |
| no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.58 | 10.71s | 7.73s (1.38x) | 4.64s (2.31x) | [90d78a91-c301-4883-beb2-cc74eb57ca16](results/regression_pipeline_tuning/20261224T083322_90d78a91-c301-4883-beb2-cc74eb57ca16.json) |
| no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.65 | 10.72s | 6.90s (1.55x) | 4.13s (2.59x) | [f3dd80ba-1d36-4470-a926-03e579f7324f](results/regression_pipeline_tuning/20261224T083259_f3dd80ba-1d36-4470-a926-03e579f7324f.json) |
| gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.59 | 9.90s | 6.88s (1.44x) | 4.16s (2.38x) | [4cc94fc9-4753-4eae-9d45-5935606b9951](results/regression_pipeline_tuning/20261224T083236_4cc94fc9-4753-4eae-9d45-5935606b9951.json) |
| gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.28 | 10.02s | 9.32s (1.08x) | 9.03s (1.11x) | [c4bb3a48-6f97-48c8-b38d-d01d622ca1f0](results/regression_pipeline_tuning/20261224T083206_c4bb3a48-6f97-48c8-b38d-d01d622ca1f0.json) |
| no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.56 | 10.73s | 7.82s (1.37x) | 4.80s (2.24x) | [a1a6bf30-d0c7-4a78-9793-5373b74359f5](results/regression_pipeline_tuning/20261224T083140_a1a6bf30-d0c7-4a78-9793-5373b74359f5.json) |
| no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.65 | 10.73s | 6.87s (1.56x) | 4.12s (2.60x) | [2e5cfd80-abda-4d53-bf2c-710ffabbcb54](results/regression_pipeline_tuning/20261224T083117_2e5cfd80-abda-4d53-bf2c-710ffabbcb54.json) |
| gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.57 | 9.92s | 6.95s (1.43x) | 4.35s (2.28x) | [00e5afe9-3efc-4a3b-94d4-9027f9cab5c3](results/regression_pipeline_tuning/20261224T083053_00e5afe9-3efc-4a3b-94d4-9027f9cab5c3.json) |
| gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.28 | 10.14s | 9.35s (1.09x) | 9.16s (1.11x) | [213bcd4e-a109-478d-8b13-17c16cb4f197](results/regression_pipeline_tuning/20261224T083024_213bcd4e-a109-478d-8b13-17c16cb4f197.json) |

#### GIL vs free-threading comparisons

| Stack / backend | GIL | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` |
| --- | --- | --- | --- | --- | --- |
| mkl / loky | gil | 0.59 | 9.60s | 6.61s (1.45x) | 4.05s (2.37x) |
| mkl / loky | no-gil | 0.58 | 10.42s | 7.61s (1.37x) | 4.51s (2.31x) |
| mkl / loky | verdict |  | gil 1.09x faster | gil 1.15x faster | gil 1.11x faster |
| mkl / threading | gil | 0.27 | 9.73s | 8.91s (1.09x) | 9.03s (1.08x) |
| mkl / threading | no-gil | 0.66 | 10.26s | 6.46s (1.59x) | 3.91s (2.62x) |
| mkl / threading | verdict |  | gil 1.05x faster | no-gil 1.38x faster | no-gil 2.31x faster |
| mkl-tbb / loky | gil | 0.58 | 9.55s | 6.55s (1.46x) | 4.11s (2.32x) |
| mkl-tbb / loky | no-gil | 0.56 | 10.42s | 7.27s (1.43x) | 4.68s (2.23x) |
| mkl-tbb / loky | verdict |  | gil 1.09x faster | gil 1.11x faster | gil 1.14x faster |
| mkl-tbb / threading | gil | 0.26 | 9.46s | 8.78s (1.08x) | 9.20s (1.03x) |
| mkl-tbb / threading | no-gil | 0.65 | 10.60s | 6.57s (1.61x) | 4.06s (2.61x) |
| mkl-tbb / threading | verdict |  | gil 1.12x faster | no-gil 1.34x faster | no-gil 2.26x faster |
| openblas-openmp / loky | gil | 0.60 | 10.03s | 6.90s (1.46x) | 4.16s (2.41x) |
| openblas-openmp / loky | no-gil | 0.58 | 10.88s | 7.58s (1.44x) | 4.67s (2.33x) |
| openblas-openmp / loky | verdict |  | gil 1.08x faster | gil 1.10x faster | gil 1.12x faster |
| openblas-openmp / threading | gil | 0.27 | 10.00s | 9.34s (1.07x) | 9.15s (1.09x) |
| openblas-openmp / threading | no-gil | 0.66 | 10.72s | 6.83s (1.57x) | 4.08s (2.63x) |
| openblas-openmp / threading | verdict |  | gil 1.07x faster | no-gil 1.37x faster | no-gil 2.25x faster |
| openblas-pthreads / loky | gil | 0.59 | 9.90s | 6.88s (1.44x) | 4.16s (2.38x) |
| openblas-pthreads / loky | no-gil | 0.58 | 10.71s | 7.73s (1.38x) | 4.64s (2.31x) |
| openblas-pthreads / loky | verdict |  | gil 1.08x faster | gil 1.12x faster | gil 1.12x faster |
| openblas-pthreads / threading | gil | 0.28 | 10.02s | 9.32s (1.08x) | 9.03s (1.11x) |
| openblas-pthreads / threading | no-gil | 0.65 | 10.72s | 6.90s (1.55x) | 4.13s (2.59x) |
| openblas-pthreads / threading | verdict |  | gil 1.07x faster | no-gil 1.35x faster | no-gil 2.18x faster |
| pypi / loky | gil | 0.57 | 9.92s | 6.95s (1.43x) | 4.35s (2.28x) |
| pypi / loky | no-gil | 0.56 | 10.73s | 7.82s (1.37x) | 4.80s (2.24x) |
| pypi / loky | verdict |  | gil 1.08x faster | gil 1.13x faster | gil 1.10x faster |
| pypi / threading | gil | 0.28 | 10.14s | 9.35s (1.09x) | 9.16s (1.11x) |
| pypi / threading | no-gil | 0.65 | 10.73s | 6.87s (1.56x) | 4.12s (2.60x) |
| pypi / threading | verdict |  | gil 1.06x faster | no-gil 1.36x faster | no-gil 2.22x faster |

##### Number of paired stacks where each variant is faster

| GIL | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` |
| --- | --- | --- | --- |
| gil | 10 | 5 | 5 |
| no-gil | 0 | 5 | 5 |


</details>

## HistGradientBoostingRegressor pipeline (OpenMP-heavy)

Loaded 16 result file(s) from `results/hgb_pipeline_tuning`.

### Intel(R) Xeon(R) 6975P-C (x86_64, 64 logical cores)

Runs: 8 total, 8 successful, 0 failed

#### Fastest (absolute duration at best n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.19 | 54.14s | 29.83s (1.82x) | 16.41s (3.30x) | 11.21s (4.83x) | 8.70s (6.23x) | 8.72s (6.21x) | [cfdb4740-a619-45ba-8b9d-64499294318d](results/hgb_pipeline_tuning/20261224T112013_cfdb4740-a619-45ba-8b9d-64499294318d.json) |
| #2 | gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.19 | 54.99s | 29.41s (1.87x) | 16.64s (3.30x) | 11.27s (4.88x) | 8.78s (6.26x) | 8.87s (6.20x) | [f9ef94ef-8031-468e-980d-3858449b1051](results/hgb_pipeline_tuning/20261224T110654_f9ef94ef-8031-468e-980d-3858449b1051.json) |
| #3 | no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.18 | 55.60s | 31.91s (1.74x) | 17.77s (3.13x) | 11.97s (4.64x) | 9.67s (5.75x) | 9.43s (5.89x) | [4c67ae19-8453-42c4-a3f7-798b8fda2612](results/hgb_pipeline_tuning/20261224T112542_4c67ae19-8453-42c4-a3f7-798b8fda2612.json) |

#### Slowest (absolute duration at best n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.03 | 55.08s | 46.87s (1.18x) | 59.60s (0.92x) | 56.29s (0.98x) | 55.55s (0.99x) | 62.92s (0.88x) | [a55560b4-de54-4d4f-a642-c687ff05a61c](results/hgb_pipeline_tuning/20261224T110115_a55560b4-de54-4d4f-a642-c687ff05a61c.json) |
| #2 | gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.03 | 53.52s | 46.43s (1.15x) | 57.31s (0.93x) | 56.23s (0.95x) | 55.50s (0.96x) | 62.35s (0.86x) | [dfd4d48b-785a-4477-a17c-8b8809739544](results/hgb_pipeline_tuning/20261224T111439_dfd4d48b-785a-4477-a17c-8b8809739544.json) |
| #3 | no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.04 | 56.01s | 30.97s (1.81x) | 29.95s (1.87x) | 17.19s (3.26x) | 10.40s (5.39x) | 46.08s (1.22x) | [97877abf-2820-4fdc-a6c8-4c3e10fa2bac](results/hgb_pipeline_tuning/20261224T112229_97877abf-2820-4fdc-a6c8-4c3e10fa2bac.json) |

#### Best scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.19 | 54.99s | 29.41s (1.87x) | 16.64s (3.30x) | 11.27s (4.88x) | 8.78s (6.26x) | 8.87s (6.20x) | [f9ef94ef-8031-468e-980d-3858449b1051](results/hgb_pipeline_tuning/20261224T110654_f9ef94ef-8031-468e-980d-3858449b1051.json) |
| #2 | gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.19 | 54.14s | 29.83s (1.82x) | 16.41s (3.30x) | 11.21s (4.83x) | 8.70s (6.23x) | 8.72s (6.21x) | [cfdb4740-a619-45ba-8b9d-64499294318d](results/hgb_pipeline_tuning/20261224T112013_cfdb4740-a619-45ba-8b9d-64499294318d.json) |
| #3 | no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.18 | 56.28s | 32.20s (1.75x) | 17.67s (3.19x) | 12.03s (4.68x) | 9.71s (5.80x) | 9.54s (5.90x) | [d48aefc9-2c18-4779-b937-ced4fddf4450](results/hgb_pipeline_tuning/20261224T111214_d48aefc9-2c18-4779-b937-ced4fddf4450.json) |

#### Worst scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.03 | 53.52s | 46.43s (1.15x) | 57.31s (0.93x) | 56.23s (0.95x) | 55.50s (0.96x) | 62.35s (0.86x) | [dfd4d48b-785a-4477-a17c-8b8809739544](results/hgb_pipeline_tuning/20261224T111439_dfd4d48b-785a-4477-a17c-8b8809739544.json) |
| #2 | gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.03 | 55.08s | 46.87s (1.18x) | 59.60s (0.92x) | 56.29s (0.98x) | 55.55s (0.99x) | 62.92s (0.88x) | [a55560b4-de54-4d4f-a642-c687ff05a61c](results/hgb_pipeline_tuning/20261224T110115_a55560b4-de54-4d4f-a642-c687ff05a61c.json) |
| #3 | no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.04 | 56.01s | 30.97s (1.81x) | 29.95s (1.87x) | 17.19s (3.26x) | 10.40s (5.39x) | 46.08s (1.22x) | [97877abf-2820-4fdc-a6c8-4c3e10fa2bac](results/hgb_pipeline_tuning/20261224T112229_97877abf-2820-4fdc-a6c8-4c3e10fa2bac.json) |

<details>
<summary>Full results and GIL vs free-threading comparisons</summary>

#### All runs

| GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.18 | 55.60s | 31.91s (1.74x) | 17.77s (3.13x) | 11.97s (4.64x) | 9.67s (5.75x) | 9.43s (5.89x) | [4c67ae19-8453-42c4-a3f7-798b8fda2612](results/hgb_pipeline_tuning/20261224T112542_4c67ae19-8453-42c4-a3f7-798b8fda2612.json) |
| no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.04 | 56.01s | 30.97s (1.81x) | 29.95s (1.87x) | 17.19s (3.26x) | 10.40s (5.39x) | 46.08s (1.22x) | [97877abf-2820-4fdc-a6c8-4c3e10fa2bac](results/hgb_pipeline_tuning/20261224T112229_97877abf-2820-4fdc-a6c8-4c3e10fa2bac.json) |
| gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.19 | 54.14s | 29.83s (1.82x) | 16.41s (3.30x) | 11.21s (4.83x) | 8.70s (6.23x) | 8.72s (6.21x) | [cfdb4740-a619-45ba-8b9d-64499294318d](results/hgb_pipeline_tuning/20261224T112013_cfdb4740-a619-45ba-8b9d-64499294318d.json) |
| gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.03 | 53.52s | 46.43s (1.15x) | 57.31s (0.93x) | 56.23s (0.95x) | 55.50s (0.96x) | 62.35s (0.86x) | [dfd4d48b-785a-4477-a17c-8b8809739544](results/hgb_pipeline_tuning/20261224T111439_dfd4d48b-785a-4477-a17c-8b8809739544.json) |
| no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.18 | 56.28s | 32.20s (1.75x) | 17.67s (3.19x) | 12.03s (4.68x) | 9.71s (5.80x) | 9.54s (5.90x) | [d48aefc9-2c18-4779-b937-ced4fddf4450](results/hgb_pipeline_tuning/20261224T111214_d48aefc9-2c18-4779-b937-ced4fddf4450.json) |
| no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.06 | 56.61s | 30.99s (1.83x) | 32.44s (1.75x) | 18.36s (3.08x) | 10.27s (5.51x) | 31.41s (1.80x) | [c1b1384f-d10c-43f2-b366-b2257b2d5619](results/hgb_pipeline_tuning/20261224T110911_c1b1384f-d10c-43f2-b366-b2257b2d5619.json) |
| gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.19 | 54.99s | 29.41s (1.87x) | 16.64s (3.30x) | 11.27s (4.88x) | 8.78s (6.26x) | 8.87s (6.20x) | [f9ef94ef-8031-468e-980d-3858449b1051](results/hgb_pipeline_tuning/20261224T110654_f9ef94ef-8031-468e-980d-3858449b1051.json) |
| gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.03 | 55.08s | 46.87s (1.18x) | 59.60s (0.92x) | 56.29s (0.98x) | 55.55s (0.99x) | 62.92s (0.88x) | [a55560b4-de54-4d4f-a642-c687ff05a61c](results/hgb_pipeline_tuning/20261224T110115_a55560b4-de54-4d4f-a642-c687ff05a61c.json) |

#### GIL vs free-threading comparisons

| Stack / backend | GIL | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| openblas-pthreads / loky | gil | 0.19 | 54.14s | 29.83s (1.82x) | 16.41s (3.30x) | 11.21s (4.83x) | 8.70s (6.23x) | 8.72s (6.21x) |
| openblas-pthreads / loky | no-gil | 0.18 | 55.60s | 31.91s (1.74x) | 17.77s (3.13x) | 11.97s (4.64x) | 9.67s (5.75x) | 9.43s (5.89x) |
| openblas-pthreads / loky | verdict |  | gil 1.03x faster | gil 1.07x faster | gil 1.08x faster | gil 1.07x faster | gil 1.11x faster | gil 1.08x faster |
| openblas-pthreads / threading | gil | 0.03 | 53.52s | 46.43s (1.15x) | 57.31s (0.93x) | 56.23s (0.95x) | 55.50s (0.96x) | 62.35s (0.86x) |
| openblas-pthreads / threading | no-gil | 0.04 | 56.01s | 30.97s (1.81x) | 29.95s (1.87x) | 17.19s (3.26x) | 10.40s (5.39x) | 46.08s (1.22x) |
| openblas-pthreads / threading | verdict |  | gil 1.05x faster | no-gil 1.50x faster | no-gil 1.91x faster | no-gil 3.27x faster | no-gil 5.34x faster | no-gil 1.35x faster |
| pypi / loky | gil | 0.19 | 54.99s | 29.41s (1.87x) | 16.64s (3.30x) | 11.27s (4.88x) | 8.78s (6.26x) | 8.87s (6.20x) |
| pypi / loky | no-gil | 0.18 | 56.28s | 32.20s (1.75x) | 17.67s (3.19x) | 12.03s (4.68x) | 9.71s (5.80x) | 9.54s (5.90x) |
| pypi / loky | verdict |  | gil 1.02x faster | gil 1.09x faster | gil 1.06x faster | gil 1.07x faster | gil 1.11x faster | gil 1.08x faster |
| pypi / threading | gil | 0.03 | 55.08s | 46.87s (1.18x) | 59.60s (0.92x) | 56.29s (0.98x) | 55.55s (0.99x) | 62.92s (0.88x) |
| pypi / threading | no-gil | 0.06 | 56.61s | 30.99s (1.83x) | 32.44s (1.75x) | 18.36s (3.08x) | 10.27s (5.51x) | 31.41s (1.80x) |
| pypi / threading | verdict |  | gil 1.03x faster | no-gil 1.51x faster | no-gil 1.84x faster | no-gil 3.07x faster | no-gil 5.41x faster | no-gil 2.00x faster |

##### Number of paired stacks where each variant is faster

| GIL | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | `n_jobs=8` | `n_jobs=16` | `n_jobs=32` |
| --- | --- | --- | --- | --- | --- | --- |
| gil | 4 | 2 | 2 | 2 | 2 | 2 |
| no-gil | 0 | 2 | 2 | 2 | 2 | 2 |


</details>

### Intel(R) Xeon(R) Processor (x86_64, 4 logical cores)

Runs: 8 total, 8 successful, 0 failed

#### Fastest (absolute duration at best n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.53 | 85.57s | 57.67s (1.48x) | 40.39s (2.12x) | [d0c28a4b-86f0-4f6f-91e9-5e4c3991b701](results/hgb_pipeline_tuning/20261224T085646_d0c28a4b-86f0-4f6f-91e9-5e4c3991b701.json) |
| #2 | gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.52 | 85.15s | 58.48s (1.46x) | 41.07s (2.07x) | [ccdaa827-b828-4f7c-9bd2-5912072aed77](results/hgb_pipeline_tuning/20261224T084254_ccdaa827-b828-4f7c-9bd2-5912072aed77.json) |
| #3 | no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.53 | 89.08s | 66.13s (1.35x) | 41.80s (2.13x) | [e3fdcc2e-1a00-46fe-b04e-4af779802edf](results/hgb_pipeline_tuning/20261224T085954_e3fdcc2e-1a00-46fe-b04e-4af779802edf.json) |

#### Slowest (absolute duration at best n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.30 | 85.33s | 84.10s (1.01x) | 71.12s (1.20x) | [fe3e77ac-f75b-4b47-a286-183a242f5ac4](results/hgb_pipeline_tuning/20261224T085242_fe3e77ac-f75b-4b47-a286-183a242f5ac4.json) |
| #2 | gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.30 | 85.23s | 85.13s (1.00x) | 71.04s (1.20x) | [a2b2b239-31dc-4a81-811d-3baa245eca84](results/hgb_pipeline_tuning/20261224T083849_a2b2b239-31dc-4a81-811d-3baa245eca84.json) |
| #3 | no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.53 | 89.06s | 67.77s (1.31x) | 42.37s (2.10x) | [77a23ca0-f2b2-4e64-90da-b301663dedd8](results/hgb_pipeline_tuning/20261224T084603_77a23ca0-f2b2-4e64-90da-b301663dedd8.json) |

#### Best scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.53 | 89.08s | 66.13s (1.35x) | 41.80s (2.13x) | [e3fdcc2e-1a00-46fe-b04e-4af779802edf](results/hgb_pipeline_tuning/20261224T085954_e3fdcc2e-1a00-46fe-b04e-4af779802edf.json) |
| #2 | gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.53 | 85.57s | 57.67s (1.48x) | 40.39s (2.12x) | [d0c28a4b-86f0-4f6f-91e9-5e4c3991b701](results/hgb_pipeline_tuning/20261224T085646_d0c28a4b-86f0-4f6f-91e9-5e4c3991b701.json) |
| #3 | no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.53 | 89.06s | 67.77s (1.31x) | 42.37s (2.10x) | [77a23ca0-f2b2-4e64-90da-b301663dedd8](results/hgb_pipeline_tuning/20261224T084603_77a23ca0-f2b2-4e64-90da-b301663dedd8.json) |

#### Worst scalability

| Rank | GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.30 | 85.23s | 85.13s (1.00x) | 71.04s (1.20x) | [a2b2b239-31dc-4a81-811d-3baa245eca84](results/hgb_pipeline_tuning/20261224T083849_a2b2b239-31dc-4a81-811d-3baa245eca84.json) |
| #2 | gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.30 | 85.33s | 84.10s (1.01x) | 71.12s (1.20x) | [fe3e77ac-f75b-4b47-a286-183a242f5ac4](results/hgb_pipeline_tuning/20261224T085242_fe3e77ac-f75b-4b47-a286-183a242f5ac4.json) |
| #3 | gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.52 | 85.15s | 58.48s (1.46x) | 41.07s (2.07x) | [ccdaa827-b828-4f7c-9bd2-5912072aed77](results/hgb_pipeline_tuning/20261224T084254_ccdaa827-b828-4f7c-9bd2-5912072aed77.json) |

<details>
<summary>Full results and GIL vs free-threading comparisons</summary>

#### All runs

| GIL | Distribution | Joblib backend | BLAS | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.52 | 88.39s | 60.71s (1.46x) | 42.09s (2.10x) | [147da03f-0d0e-426e-9a6e-5d8bebf14698](results/hgb_pipeline_tuning/20261224T090315_147da03f-0d0e-426e-9a6e-5d8bebf14698.json) |
| no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.53 | 89.08s | 66.13s (1.35x) | 41.80s (2.13x) | [e3fdcc2e-1a00-46fe-b04e-4af779802edf](results/hgb_pipeline_tuning/20261224T085954_e3fdcc2e-1a00-46fe-b04e-4af779802edf.json) |
| gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 0.53 | 85.57s | 57.67s (1.48x) | 40.39s (2.12x) | [d0c28a4b-86f0-4f6f-91e9-5e4c3991b701](results/hgb_pipeline_tuning/20261224T085646_d0c28a4b-86f0-4f6f-91e9-5e4c3991b701.json) |
| gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 0.30 | 85.33s | 84.10s (1.01x) | 71.12s (1.20x) | [fe3e77ac-f75b-4b47-a286-183a242f5ac4](results/hgb_pipeline_tuning/20261224T085242_fe3e77ac-f75b-4b47-a286-183a242f5ac4.json) |
| no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.52 | 87.95s | 60.64s (1.45x) | 42.18s (2.09x) | [be4e0188-aa34-49b9-80ff-5bcca5455d51](results/hgb_pipeline_tuning/20261224T084926_be4e0188-aa34-49b9-80ff-5bcca5455d51.json) |
| no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.53 | 89.06s | 67.77s (1.31x) | 42.37s (2.10x) | [77a23ca0-f2b2-4e64-90da-b301663dedd8](results/hgb_pipeline_tuning/20261224T084603_77a23ca0-f2b2-4e64-90da-b301663dedd8.json) |
| gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 0.52 | 85.15s | 58.48s (1.46x) | 41.07s (2.07x) | [ccdaa827-b828-4f7c-9bd2-5912072aed77](results/hgb_pipeline_tuning/20261224T084254_ccdaa827-b828-4f7c-9bd2-5912072aed77.json) |
| gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 0.30 | 85.23s | 85.13s (1.00x) | 71.04s (1.20x) | [a2b2b239-31dc-4a81-811d-3baa245eca84](results/hgb_pipeline_tuning/20261224T083849_a2b2b239-31dc-4a81-811d-3baa245eca84.json) |

#### GIL vs free-threading comparisons

| Stack / backend | GIL | Parallel efficiency | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` |
| --- | --- | --- | --- | --- | --- |
| openblas-pthreads / loky | gil | 0.53 | 85.57s | 57.67s (1.48x) | 40.39s (2.12x) |
| openblas-pthreads / loky | no-gil | 0.52 | 88.39s | 60.71s (1.46x) | 42.09s (2.10x) |
| openblas-pthreads / loky | verdict |  | gil 1.03x faster | gil 1.05x faster | gil 1.04x faster |
| openblas-pthreads / threading | gil | 0.30 | 85.33s | 84.10s (1.01x) | 71.12s (1.20x) |
| openblas-pthreads / threading | no-gil | 0.53 | 89.08s | 66.13s (1.35x) | 41.80s (2.13x) |
| openblas-pthreads / threading | verdict |  | gil 1.04x faster | no-gil 1.27x faster | no-gil 1.70x faster |
| pypi / loky | gil | 0.52 | 85.15s | 58.48s (1.46x) | 41.07s (2.07x) |
| pypi / loky | no-gil | 0.52 | 87.95s | 60.64s (1.45x) | 42.18s (2.09x) |
| pypi / loky | verdict |  | gil 1.03x faster | gil 1.04x faster | gil 1.03x faster |
| pypi / threading | gil | 0.30 | 85.23s | 85.13s (1.00x) | 71.04s (1.20x) |
| pypi / threading | no-gil | 0.53 | 89.06s | 67.77s (1.31x) | 42.37s (2.10x) |
| pypi / threading | verdict |  | gil 1.04x faster | no-gil 1.26x faster | no-gil 1.68x faster |

##### Number of paired stacks where each variant is faster

| GIL | `n_jobs=1` | `n_jobs=2` | `n_jobs=4` |
| --- | --- | --- | --- |
| gil | 4 | 2 | 2 |
| no-gil | 0 | 2 | 2 |


</details>

