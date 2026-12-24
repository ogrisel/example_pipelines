"""Helpers shared by the pipeline tuning benchmark scripts."""

import json
import os
import platform
import signal
import subprocess
import sys
import sysconfig
import tempfile
import time
import traceback
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, distribution
from pathlib import Path
from urllib.parse import urlparse

import cloudpickle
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


def _atomic_write_text(path, text):
    temporary_path = path.with_name(path.name + ".tmp")
    temporary_path.write_text(text, encoding="utf-8")
    temporary_path.replace(path)


def _write_worker_result(path, result):
    _atomic_write_text(path, json.dumps(result))


def _fit_worker_main(argv):
    if len(argv) != 7 or argv[1] != "--fit-worker":
        raise SystemExit(
            "usage: benchmark_utils.py --fit-worker "
            "PAYLOAD READY RESULT N_JOBS BACKEND"
        )
    payload_path, ready_path, result_path = map(Path, argv[2:5])
    n_jobs = int(argv[5])
    backend = argv[6]
    started_at = None
    try:
        with payload_path.open("rb") as file:
            fit_search = cloudpickle.load(file)
        with joblib.parallel_config(backend=backend):
            Parallel(n_jobs=n_jobs)([delayed(lambda: None)() for _ in range(10)])
            started_at = time.monotonic()
            _atomic_write_text(ready_path, str(started_at))
            best_r2 = fit_search(n_jobs)
        result = {
            "duration_s": time.monotonic() - started_at,
            "best_r2": float(best_r2),
            "error": None,
        }
    except Exception:
        result = {
            "duration_s": (
                time.monotonic() - started_at if started_at is not None else None
            ),
            "best_r2": None,
            "error": traceback.format_exc(),
        }
    _write_worker_result(result_path, result)


def _terminate_fit_process(process):
    if os.name == "posix":
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    elif os.name == "nt":
        subprocess.run(
            ["taskkill", "/F", "/T", "/PID", str(process.pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
    else:
        raise RuntimeError(
            f"Hard fit timeouts are unsupported on platform {platform.system()}"
        )
    try:
        process.wait(timeout=10)
    except subprocess.TimeoutExpired as error:
        raise RuntimeError("Failed to terminate the timed-out fit process") from error


def _run_fit_subprocess(payload_path, directory, n_jobs, backend, timeout_s):
    ready_path = directory / f"ready-{n_jobs}"
    result_path = directory / f"result-{n_jobs}.json"
    command = [
        sys.executable,
        str(Path(__file__).resolve()),
        "--fit-worker",
        str(payload_path),
        str(ready_path),
        str(result_path),
        str(n_jobs),
        backend,
    ]
    if os.name == "posix":
        process = subprocess.Popen(command, start_new_session=True)
    elif os.name == "nt":
        process = subprocess.Popen(
            command, creationflags=subprocess.CREATE_NEW_PROCESS_GROUP
        )
    else:
        raise RuntimeError(
            f"Hard fit timeouts are unsupported on platform {platform.system()}"
        )

    started_at = None
    deadline = None
    try:
        while True:
            if started_at is None and ready_path.exists():
                started_at = float(ready_path.read_text(encoding="utf-8"))
                if timeout_s is not None:
                    deadline = started_at + timeout_s
            if result_path.exists():
                process.wait(timeout=10)
                return json.loads(result_path.read_text(encoding="utf-8"))
            returncode = process.poll()
            if returncode is not None:
                return {
                    "duration_s": None,
                    "best_r2": None,
                    "error": (
                        f"Fit worker exited with code {returncode} without a result"
                    ),
                }
            if deadline is not None and time.monotonic() >= deadline:
                duration_s = time.monotonic() - started_at
                _terminate_fit_process(process)
                return {
                    "duration_s": duration_s,
                    "best_r2": None,
                    "error": "interrupted",
                }
            time.sleep(0.01)
    finally:
        if process.poll() is None:
            _terminate_fit_process(process)


def run_scalability_benchmark(fit_search, n_jobs_list, run_record, capture_errors=True):
    """Time isolated fits with a hard 1.5x baseline deadline after n_jobs=1."""
    backend = run_record["run"]["joblib_backend"]
    baseline_duration_s = None
    with tempfile.TemporaryDirectory(prefix="pipeline-tuning-") as temporary_directory:
        directory = Path(temporary_directory)
        payload_path = directory / "fit-search.cloudpickle"
        with payload_path.open("wb") as file:
            cloudpickle.dump(fit_search, file)

        for n_jobs in n_jobs_list:
            n_jobs = int(n_jobs)
            if n_jobs > 1 and baseline_duration_s is None:
                raise RuntimeError(
                    "A successful n_jobs=1 baseline is required to enforce fit timeouts"
                )
            timeout_s = (
                1.5 * baseline_duration_s
                if n_jobs > 1 and baseline_duration_s is not None
                else None
            )
            timing_record = {
                "recorded_at": datetime.now(timezone.utc).isoformat(),
                "n_jobs": n_jobs,
                "duration_s": None,
                "speedup": None,
                "best_r2": None,
                "error": None,
            }
            run_record["timings"].append(timing_record)
            outcome = _run_fit_subprocess(
                payload_path, directory, n_jobs, backend, timeout_s
            )
            timing_record["duration_s"] = outcome["duration_s"]
            timing_record["best_r2"] = outcome["best_r2"]
            timing_record["error"] = outcome["error"]

            if outcome["error"] == "interrupted":
                print(
                    f"n_jobs: {n_jobs}, interrupted after "
                    f"{outcome['duration_s']:.3f} s"
                )
                continue
            if outcome["error"] is not None:
                if not capture_errors:
                    raise RuntimeError(outcome["error"])
                duration_s = outcome["duration_s"]
                duration_msg = (
                    f"{duration_s:.3f} s"
                    if duration_s is not None
                    else "unknown duration"
                )
                print(
                    f"n_jobs: {n_jobs}, failed after {duration_msg}"
                )
                continue

            duration = outcome["duration_s"]
            best_r2 = outcome["best_r2"]
            if n_jobs == 1:
                baseline_duration_s = duration
            if baseline_duration_s is not None:
                timing_record["speedup"] = baseline_duration_s / duration
                speedup_msg = f"speedup: {timing_record['speedup']:.2f}x"
            else:
                speedup_msg = "speedup: n/a"
            print(
                f"n_jobs: {n_jobs}, duration: {duration:.3f} s, {speedup_msg}, "
                f"Best R2: {best_r2:.4f}"
            )


if __name__ == "__main__":
    _fit_worker_main(sys.argv)
