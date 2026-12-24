# CPython 3.14.11 PR #163289 backport

This directory builds CPython from the `v3.14.11` tag
(`28de0e370c679378fe11ef1de8aecc6df1329e99`) with only the runtime changes from
`gh-158901-handoff-timer` at `98a9ae0478d980387d0ff530558506a85dfe0683`.
The patch rate-limits contended `PyMutex` handoffs and keeps woken waiters at
the front of the parking-lot queue. It touches only:

- `Include/internal/pycore_parking_lot.h`
- `Python/lock.c`
- `Python/parking_lot.c`

The root workspace adds `cpython-pr163289/activate.sh` only to the five Linux
free-threading environments. Pixi still locks and installs the stock
`python-freethreading` 3.14 packages, which provide the cp314t package metadata
and ABI-compatible dependencies. Activation builds the patched interpreter on
first use and prepends its binary and shared library. `PYTHONHOME` keeps each
environment's own standard library and site-packages, so the five environments
do not share installed Python packages.

The build is cached under the root `.pixi/cpython-pr163289` directory. A
fingerprint of the patch, build script, and locked build dependencies triggers
a clean rebuild when any of them changes. The nested `pixi.lock` pins the
compiler and library packages; OpenSSL is constrained to 3.x because CPython
3.14.11 does not build against OpenSSL 4. No temporary or machine-specific
paths are stored in the tracked files.

To rebuild explicitly after changing the nested build manifest, run:

```bash
pixi lock --manifest-path cpython-pr163289/pixi.toml
bash cpython-pr163289/build.sh
```

GIL environments, non-Linux platforms, and the macOS-only
`newaccelerate-freethreading` environment do not include this activation
feature and continue to use their existing interpreters.
