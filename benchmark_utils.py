"""Helpers shared by the pipeline tuning benchmark scripts."""

import json
import os
import platform
import subprocess
import sys
import sysconfig
import time
import traceback
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, distribution
from pathlib import Path
from urllib.parse import urlparse

import joblib
import threadpoolctl
from sklearn.utils.parallel import Parallel, delayed


def write_json_result(path, record):
    with path.open("w", encoding="utf-8") as file:
        json.dump(record, file, indent=2, sort_keys=True)
        file.write("\n")


def _run_command(args):
    try:
        return subprocess.check_output(
            args, text=True, stderr=subprocess.DEVNULL
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def _gil_enabled():
    if hasattr(sys, "_is_gil_enabled"):
        return sys._is_gil_enabled()
    return sysconfig.get_config_var("Py_GIL_DISABLED") != 1


def _linux_cpuinfo():
    info = {}
    try:
        with open("/proc/cpuinfo", encoding="utf-8") as file:
            for line in file:
                if ":" not in line:
                    continue
                key, value = (part.strip() for part in line.split(":", 1))
                if key in {"vendor_id", "model name", "cpu cores"}:
                    info[key] = value
    except OSError:
        pass
    return info


def _cpu_details():
    family = platform.system()
    details = {
        "architecture": platform.machine(),
        "manufacturer": None,
        "model": None,
        "physical_cores": joblib.cpu_count(only_physical_cores=True),
        "logical_cores": joblib.cpu_count(only_physical_cores=False),
    }

    if family == "Darwin":
        brand = _run_command(["sysctl", "-n", "machdep.cpu.brand_string"])
        details["model"] = brand
        if brand:
            if "Apple" in brand:
                details["manufacturer"] = "Apple"
            elif "Intel" in brand:
                details["manufacturer"] = "Intel"
    elif family == "Linux":
        cpuinfo = _linux_cpuinfo()
        details["manufacturer"] = cpuinfo.get("vendor_id")
        details["model"] = cpuinfo.get("model name")
    elif family == "Windows":
        details["manufacturer"] = platform.processor() or None
        details["model"] = _run_command(["wmic", "cpu", "get", "Name", "/value"])
        if details["model"]:
            for line in details["model"].splitlines():
                if line.startswith("Name="):
                    details["model"] = line.split("=", 1)[1].strip()
                    break

    return details


def _normalize_channel_url(channel_url):
    if not channel_url:
        return None

    if channel_url.startswith("pypi"):
        return "pypi.org"

    parsed = urlparse(channel_url)
    if parsed.scheme == "file":
        # Built from source by pixi: do not record a machine-specific path.
        return "local-build"
    if parsed.netloc in {"pypi.org", "files.pythonhosted.org"}:
        return "pypi.org"

    path_parts = [part for part in parsed.path.split("/") if part]
    if parsed.netloc in {"conda.anaconda.org", "anaconda.org"} and path_parts:
        return path_parts[0]

    if parsed.netloc:
        return parsed.netloc

    return channel_url


def _conda_package_channel(package_name):
    conda_prefix = os.environ.get("CONDA_PREFIX")
    if not conda_prefix:
        return None

    meta_dir = Path(conda_prefix) / "conda-meta"
    if not meta_dir.is_dir():
        return None

    for meta_file in sorted(meta_dir.glob(f"{package_name}-*.json")):
        try:
            metadata = json.loads(meta_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if metadata.get("name") != package_name:
            continue
        channel_url = metadata.get("channel") or metadata.get("url")
        return _normalize_channel_url(channel_url)

    return None


def _pixi_environment():
    return os.environ.get("PIXI_ENVIRONMENT_NAME")


def _package_info(package_name):
    try:
        dist = distribution(package_name)
    except PackageNotFoundError:
        return {"version": None, "channel": None}

    info = {"version": dist.version, "channel": _conda_package_channel(package_name)}
    if info["channel"] is not None:
        return info

    try:
        installer = dist.read_text("INSTALLER").strip()
    except (FileNotFoundError, OSError, TypeError):
        installer = None

    if installer in {"pip", "uv", "uv-pixi"}:
        info["channel"] = "pypi.org"
        return info

    try:
        direct_url = json.loads(dist.read_text("direct_url.json"))
        info["channel"] = (
            _normalize_channel_url(direct_url.get("url", "")) or "pypi.org"
        )
    except (FileNotFoundError, OSError, TypeError, json.JSONDecodeError):
        pass

    return info


def _threadpool_libraries():
    libraries = list(threadpoolctl.threadpool_info())
    for library in libraries:
        # "prefix" is enough to identify the library.
        del library["filepath"]

    # On macOS, if the BLAS library is not found, add a new entry for the
    # newaccelerate library which is currently not visible by threadpoolctl.
    if platform.system() == "Darwin" and not any(
        library["user_api"] == "blas" for library in libraries
    ):
        libraries.append(
            {
                "user_api": "blas",
                "internal_api": "newaccelerate",
                "version": None,
                "threading_layer": None,
                "num_threads": None,
                "architecture": None,
            }
        )
    return libraries


def create_run_record(
    *,
    run_id,
    script,
    joblib_backend,
    array_api_namespace,
    device,
    max_n_workers,
    n_iter,
    cv,
    openml_data_id,
    results_file,
    extra_packages=(),
):
    packages = {
        package: _package_info(package)
        for package in (
            "numpy",
            "scipy",
            "scikit-learn",
            "pandas",
            "joblib",
            "threadpoolctl",
            *extra_packages,
        )
    }
    cpu = _cpu_details()

    return {
        "run_id": str(run_id),
        "recorded_at": datetime.now(timezone.utc).isoformat(),
        "results_file": results_file,
        "run": {
            "joblib_backend": joblib_backend,
            "array_api_namespace": array_api_namespace,
            "device": device,
            "max_n_workers": max_n_workers,
        },
        "benchmark": {
            "script": script,
            "openml_data_id": openml_data_id,
            "n_iter": n_iter,
            "cv_n_splits": cv.n_splits,
            "cv_test_size": cv.test_size,
            "random_state": cv.random_state,
        },
        "system": {
            "python": {
                "version": sys.version.replace("\n", " "),
                "gil_enabled": _gil_enabled(),
            },
            "os": {
                "family": platform.system(),
                "version": platform.release(),
                "platform": platform.platform(),
            },
            "cpu": cpu,
            "pixi": {
                "environment": _pixi_environment(),
            },
            "packages": packages,
            "threadpool_libraries": _threadpool_libraries(),
        },
        "timings": [],
    }


def run_scalability_benchmark(fit_search, n_jobs_list, run_record, capture_errors=True):
    """Time ``fit_search(n_jobs)`` for each ``n_jobs`` and append to ``run_record``.

    ``fit_search`` must return the best cross-validated R2 score of the search.
    """
    for n_jobs in n_jobs_list:
        # Warm-up joblib workers to ignore the process startup overhead: nominally,
        # Python programs should not change the number of workers so often.
        Parallel(n_jobs=n_jobs)([delayed(lambda: None)() for _ in range(10)])

        timing_record = {
            "recorded_at": datetime.now(timezone.utc).isoformat(),
            "n_jobs": int(n_jobs),
            "duration_s": None,
            "speedup": None,
            "best_r2": None,
            "error": None,
        }
        run_record["timings"].append(timing_record)
        tic = time.time()
        try:
            best_r2 = fit_search(n_jobs)
        except Exception:
            if not capture_errors:
                raise
            timing_record["duration_s"] = time.time() - tic
            timing_record["error"] = traceback.format_exc()
            print(f"n_jobs: {n_jobs}, failed after {timing_record['duration_s']:.3f} s")
            continue

        duration = time.time() - tic
        timing_record["duration_s"] = duration
        timing_record["best_r2"] = float(best_r2)
        baseline = run_record["timings"][0]
        if baseline["error"] is None:
            timing_record["speedup"] = baseline["duration_s"] / duration
            speedup_msg = f"speedup: {timing_record['speedup']:.2f}x"
        else:
            speedup_msg = "speedup: n/a"
        print(
            f"n_jobs: {n_jobs}, duration: {duration:.3f} s, {speedup_msg}, "
            f"Best R2: {best_r2:.4f}"
        )
