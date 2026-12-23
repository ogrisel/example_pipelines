# HGB pipeline tuning results

Loaded 8 result file(s) from `results/hgb_pipeline_tuning`.

## Intel(R) Xeon(R) Processor (x86_64, 4 logical cores)

Runs: 8 total, 8 successful, 0 failed

### Most efficient (absolute speed)

| Rank | GIL | Distribution | Joblib backend | BLAS | Baseline | Best | Run |
| --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 84.30s | 39.09s @ n_jobs=4 | [f4deeec9-9df5-4f89-8cca-44d9642d92a3](results/hgb_pipeline_tuning/20261223T172737_f4deeec9-9df5-4f89-8cca-44d9642d92a3.json) |
| #2 | gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 84.35s | 39.40s @ n_jobs=4 | [245e750e-c322-4df6-b1ae-d6dad6ec93cc](results/hgb_pipeline_tuning/20261223T171406_245e750e-c322-4df6-b1ae-d6dad6ec93cc.json) |
| #3 | no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 86.59s | 40.14s @ n_jobs=4 | [861602c9-6d5e-44e4-8e2b-e63492894e2c](results/hgb_pipeline_tuning/20261223T171711_861602c9-6d5e-44e4-8e2b-e63492894e2c.json) |

### Slowest (absolute duration at any n_jobs)

| Rank | GIL | Distribution | Joblib backend | BLAS | Duration | Run |
| --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 87.06s @ n_jobs=1 | [b173882f-e2f2-4f37-b5a1-41b75ed2f883](results/hgb_pipeline_tuning/20261223T173042_b173882f-e2f2-4f37-b5a1-41b75ed2f883.json) |
| #2 | no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 86.84s @ n_jobs=1 | [f7f16601-b029-4f75-8689-bce8bdc3a5dd](results/hgb_pipeline_tuning/20261223T172026_f7f16601-b029-4f75-8689-bce8bdc3a5dd.json) |
| #3 | no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 86.70s @ n_jobs=1 | [9910338d-e89a-4bdc-a046-88eafe0b31d8](results/hgb_pipeline_tuning/20261223T173357_9910338d-e89a-4bdc-a046-88eafe0b31d8.json) |

### Most efficient (scalability)

| Rank | GIL | Distribution | Joblib backend | BLAS | Speedup | Parallel efficiency | Duration | Baseline | Best | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 2.16x | 0.54 | 40.32s @ n_jobs=4 | 87.06s | 40.32s @ n_jobs=4 | [b173882f-e2f2-4f37-b5a1-41b75ed2f883](results/hgb_pipeline_tuning/20261223T173042_b173882f-e2f2-4f37-b5a1-41b75ed2f883.json) |
| #2 | no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 2.16x | 0.54 | 40.14s @ n_jobs=4 | 86.59s | 40.14s @ n_jobs=4 | [861602c9-6d5e-44e4-8e2b-e63492894e2c](results/hgb_pipeline_tuning/20261223T171711_861602c9-6d5e-44e4-8e2b-e63492894e2c.json) |
| #3 | gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 2.16x | 0.54 | 39.09s @ n_jobs=4 | 84.30s | 39.09s @ n_jobs=4 | [f4deeec9-9df5-4f89-8cca-44d9642d92a3](results/hgb_pipeline_tuning/20261223T172737_f4deeec9-9df5-4f89-8cca-44d9642d92a3.json) |

### Most problematic (lack of scalability)

| Rank | GIL | Distribution | Joblib backend | BLAS | Baseline | Best | Peak speedup | Speedup @ max | Slowdown @ max | Max-core efficiency | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #1 | gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 84.25s | 70.52s @ n_jobs=4 | 1.19x (70.52s @ n_jobs=4) | 1.19x (70.52s @ n_jobs=4) | 0.84x | 0.30 | [913051a4-c6aa-454a-9788-e0066f057fcb](results/hgb_pipeline_tuning/20261223T172337_913051a4-c6aa-454a-9788-e0066f057fcb.json) |
| #2 | gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 84.74s | 69.91s @ n_jobs=4 | 1.21x (69.91s @ n_jobs=4) | 1.21x (69.91s @ n_jobs=4) | 0.83x | 0.30 | [307303b6-c17a-4b7a-b96c-87f5dc7ea559](results/hgb_pipeline_tuning/20261223T171005_307303b6-c17a-4b7a-b96c-87f5dc7ea559.json) |
| #3 | no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 86.84s | 40.97s @ n_jobs=4 | 2.12x (40.97s @ n_jobs=4) | 2.12x (40.97s @ n_jobs=4) | 0.47x | 0.53 | [f7f16601-b029-4f75-8689-bce8bdc3a5dd](results/hgb_pipeline_tuning/20261223T172026_f7f16601-b029-4f75-8689-bce8bdc3a5dd.json) |

<details>
<summary>Full results and GIL vs free-threading comparisons</summary>

### All runs

| GIL | Distribution | Joblib backend | BLAS | Baseline | Best | Peak speedup | Speedup @ max | Peak parallel efficiency | Max-core parallel efficiency | Slowdown @ max | Run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no-gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 86.70s | 40.72s @ n_jobs=4 | 2.13x (40.72s @ n_jobs=4) | 2.13x (40.72s @ n_jobs=4) | 0.53 | 0.53 | 0.47x | [9910338d-e89a-4bdc-a046-88eafe0b31d8](results/hgb_pipeline_tuning/20261223T173357_9910338d-e89a-4bdc-a046-88eafe0b31d8.json) |
| no-gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 87.06s | 40.32s @ n_jobs=4 | 2.16x (40.32s @ n_jobs=4) | 2.16x (40.32s @ n_jobs=4) | 0.54 | 0.54 | 0.46x | [b173882f-e2f2-4f37-b5a1-41b75ed2f883](results/hgb_pipeline_tuning/20261223T173042_b173882f-e2f2-4f37-b5a1-41b75ed2f883.json) |
| gil | conda-forge | loky | OpenBLAS (Cooperlake, pthreads) | 84.30s | 39.09s @ n_jobs=4 | 2.16x (39.09s @ n_jobs=4) | 2.16x (39.09s @ n_jobs=4) | 0.54 | 0.54 | 0.46x | [f4deeec9-9df5-4f89-8cca-44d9642d92a3](results/hgb_pipeline_tuning/20261223T172737_f4deeec9-9df5-4f89-8cca-44d9642d92a3.json) |
| gil | conda-forge | threading | OpenBLAS (Cooperlake, pthreads) | 84.25s | 70.52s @ n_jobs=4 | 1.19x (70.52s @ n_jobs=4) | 1.19x (70.52s @ n_jobs=4) | 0.30 | 0.30 | 0.84x | [913051a4-c6aa-454a-9788-e0066f057fcb](results/hgb_pipeline_tuning/20261223T172337_913051a4-c6aa-454a-9788-e0066f057fcb.json) |
| no-gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 86.84s | 40.97s @ n_jobs=4 | 2.12x (40.97s @ n_jobs=4) | 2.12x (40.97s @ n_jobs=4) | 0.53 | 0.53 | 0.47x | [f7f16601-b029-4f75-8689-bce8bdc3a5dd](results/hgb_pipeline_tuning/20261223T172026_f7f16601-b029-4f75-8689-bce8bdc3a5dd.json) |
| no-gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 86.59s | 40.14s @ n_jobs=4 | 2.16x (40.14s @ n_jobs=4) | 2.16x (40.14s @ n_jobs=4) | 0.54 | 0.54 | 0.46x | [861602c9-6d5e-44e4-8e2b-e63492894e2c](results/hgb_pipeline_tuning/20261223T171711_861602c9-6d5e-44e4-8e2b-e63492894e2c.json) |
| gil | pypi | loky | OpenBLAS (SkylakeX, pthreads) | 84.35s | 39.40s @ n_jobs=4 | 2.14x (39.40s @ n_jobs=4) | 2.14x (39.40s @ n_jobs=4) | 0.54 | 0.54 | 0.47x | [245e750e-c322-4df6-b1ae-d6dad6ec93cc](results/hgb_pipeline_tuning/20261223T171406_245e750e-c322-4df6-b1ae-d6dad6ec93cc.json) |
| gil | pypi | threading | OpenBLAS (SkylakeX, pthreads) | 84.74s | 69.91s @ n_jobs=4 | 1.21x (69.91s @ n_jobs=4) | 1.21x (69.91s @ n_jobs=4) | 0.30 | 0.30 | 0.83x | [307303b6-c17a-4b7a-b96c-87f5dc7ea559](results/hgb_pipeline_tuning/20261223T171005_307303b6-c17a-4b7a-b96c-87f5dc7ea559.json) |

### GIL vs free-threading comparisons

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

#### Summary across paired stacks

| Metric | GIL wins | No-GIL wins |
| --- | --- | --- |
| single-thread baseline | 4 | 0 |
| best duration | 2 | 2 |
| peak speedup | 2 | 2 |
| speedup at max cores | 2 | 2 |


</details>

