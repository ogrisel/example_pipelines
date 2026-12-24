#!/usr/bin/env python3
"""Analyze pipeline tuning benchmark results by pipeline and hardware."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path

REPORT_ROOT = Path(__file__).resolve().parent
RESULTS_ROOT = REPORT_ROOT / "results"
RESULTS_DIR = RESULTS_ROOT / "regression_pipeline_tuning"

# Name of the results subfolder and title of the report section of each pipeline.
PIPELINES = {
    "regression_pipeline_tuning": "Nystroem + RidgeCV pipeline (BLAS-heavy)",
    "hgb_pipeline_tuning": "HistGradientBoostingRegressor pipeline (OpenMP-heavy)",
}


@dataclass(frozen=True)
class HardwareKey:
    model: str | None
    architecture: str | None
    logical_cores: int | None

    def label(self) -> str:
        model = self.model or "unknown CPU"
        arch = self.architecture or "unknown arch"
        cores = self.logical_cores if self.logical_cores is not None else "?"
        return f"{model} ({arch}, {cores} logical cores)"


@dataclass(frozen=True)
class SetupKey:
    pixi_environment: str | None
    joblib_backend: str | None
    gil_enabled: bool | None

    def label(self) -> str:
        env = self.pixi_environment or "unknown-env"
        backend = self.joblib_backend or "unknown-backend"
        gil = "gil" if self.gil_enabled else "no-gil" if self.gil_enabled is False else "gil=?"
        return f"{env} / {backend} / {gil}"


@dataclass(frozen=True)
class GilComparisonKey:
    stack_family: str
    joblib_backend: str

    def label(self) -> str:
        return f"{self.stack_family} / {self.joblib_backend}"


@dataclass
class GilComparison:
    key: GilComparisonKey
    gil_run: RunAnalysis | None
    freethreading_run: RunAnalysis | None


@dataclass(frozen=True)
class BlasInfo:
    implementation: str | None
    openblas_coretype: str | None
    threading_layer: str | None

    def label(self) -> str:
        if self.implementation is None:
            return "n/a"
        if self.implementation == "OpenBLAS":
            details = [
                detail
                for detail in (
                    self.openblas_coretype,
                    self.threading_layer,
                )
                if detail
            ]
            if details:
                return f"OpenBLAS ({', '.join(details)})"
            return "OpenBLAS"
        if self.implementation == "MKL" and self.threading_layer:
            return f"MKL ({self.threading_layer})"
        return self.implementation


@dataclass(frozen=True)
class TimingPoint:
    n_jobs: int
    duration_s: float | None
    error: str | None


@dataclass
class RunAnalysis:
    run_id: str
    results_file: str
    hardware: HardwareKey
    setup: SetupKey
    distribution: str | None
    blas: BlasInfo
    baseline_duration_s: float | None
    best_duration_s: float | None
    best_n_jobs: int | None
    peak_duration_s: float | None
    peak_speedup: float | None
    peak_speedup_n_jobs: int | None
    max_n_jobs: int | None
    max_duration_s: float | None
    speedup_at_max_n_jobs: float | None
    parallel_efficiency_at_peak: float | None
    parallel_efficiency_at_max: float | None
    slowdown_at_max: float | None
    failed: bool
    timing_points: list[TimingPoint]

    @property
    def setup_label(self) -> str:
        return self.setup.label()

    @property
    def sort_key(self) -> tuple:
        return (
            self.distribution or "",
            stack_family(self.setup.pixi_environment) or "",
            self.setup.pixi_environment or "",
            self.setup.joblib_backend or "",
            0 if self.setup.gil_enabled else 1 if self.setup.gil_enabled is False else 2,
        )


RUN_CONFIG_HEADERS = ["Pixi env", "Joblib backend"]


def distribution_from_record(record: dict) -> str | None:
    packages = record.get("system", {}).get("packages", {})
    numpy_info = packages.get("numpy", {})
    channel = numpy_info.get("channel")
    if channel == "pypi.org":
        return "pypi"
    if channel == "conda-forge":
        return "conda-forge"
    return channel


def fmt_joblib_backend(joblib_backend: str | None) -> str:
    return joblib_backend or "n/a"


def run_config_columns(run: RunAnalysis) -> list[str]:
    return [
        run.setup.pixi_environment or "unknown-env",
        fmt_joblib_backend(run.setup.joblib_backend),
    ]


def hardware_key(record: dict) -> HardwareKey:
    cpu = record["system"]["cpu"]
    return HardwareKey(
        model=cpu.get("model"),
        architecture=cpu.get("architecture"),
        logical_cores=cpu.get("logical_cores"),
    )


def setup_key(record: dict) -> SetupKey:
    return SetupKey(
        pixi_environment=record.get("system", {}).get("pixi", {}).get("environment"),
        joblib_backend=record["run"].get("joblib_backend"),
        gil_enabled=record["system"]["python"].get("gil_enabled"),
    )


def blas_info_from_record(record: dict) -> BlasInfo:
    libraries = record.get("system", {}).get("threadpool_libraries", [])
    blas_libraries = [
        library for library in libraries if library.get("user_api") == "blas"
    ]
    if not blas_libraries:
        return BlasInfo(
            implementation=None,
            openblas_coretype=None,
            threading_layer=None,
        )

    library = blas_libraries[0]
    internal_api = library.get("internal_api")
    coretype = library.get("architecture")
    threading_layer = library.get("threading_layer")

    if internal_api == "newaccelerate":
        return BlasInfo(
            implementation="Accelerate",
            openblas_coretype=None,
            threading_layer=None,
        )
    if internal_api == "mkl":
        return BlasInfo(
            implementation="MKL",
            openblas_coretype=None,
            threading_layer=threading_layer,
        )
    if internal_api == "openblas":
        return BlasInfo(
            implementation="OpenBLAS",
            openblas_coretype=coretype,
            threading_layer=threading_layer,
        )

    return BlasInfo(
        implementation=internal_api,
        openblas_coretype=coretype,
        threading_layer=threading_layer,
    )


def stack_family(pixi_environment: str | None) -> str | None:
    if not pixi_environment:
        return None
    for suffix in ("-freethreading", "-gil"):
        if pixi_environment.endswith(suffix):
            return pixi_environment[: -len(suffix)]
    return pixi_environment


def gil_comparison_key(analysis: RunAnalysis) -> GilComparisonKey | None:
    family = stack_family(analysis.setup.pixi_environment)
    backend = analysis.setup.joblib_backend
    if family is None or backend is None:
        return None
    return GilComparisonKey(stack_family=family, joblib_backend=backend)


def group_gil_comparisons(runs: list[RunAnalysis]) -> list[GilComparison]:
    buckets: dict[GilComparisonKey, dict[bool | None, RunAnalysis]] = {}
    for run in runs:
        key = gil_comparison_key(run)
        if key is None:
            continue
        buckets.setdefault(key, {})[run.setup.gil_enabled] = run

    comparisons = []
    for key in sorted(buckets, key=lambda item: item.label()):
        variants = buckets[key]
        comparisons.append(
            GilComparison(
                key=key,
                gil_run=variants.get(True),
                freethreading_run=variants.get(False),
            )
        )
    return comparisons


def successful_timings(record: dict) -> list[dict]:
    return [
        timing
        for timing in record.get("timings", [])
        if timing.get("error") is None
        and timing.get("duration_s") is not None
        and not timing.get("interrupted", False)
        and timing.get("status")
        not in {"failed", "interrupted", "cancelled", "canceled"}
    ]


def analyze_record(record: dict) -> RunAnalysis:
    timings = successful_timings(record)
    timing_points = [
        TimingPoint(
            n_jobs=timing["n_jobs"],
            duration_s=timing.get("duration_s"),
            error=timing.get("error"),
        )
        for timing in record.get("timings", [])
    ]
    hardware = hardware_key(record)
    setup = setup_key(record)
    distribution = distribution_from_record(record)
    blas = blas_info_from_record(record)

    if not timings:
        return RunAnalysis(
            run_id=record.get("run_id", ""),
            results_file=record.get("results_file", ""),
            hardware=hardware,
            setup=setup,
            distribution=distribution,
            blas=blas,
            baseline_duration_s=None,
            best_duration_s=None,
            best_n_jobs=None,
            peak_duration_s=None,
            peak_speedup=None,
            peak_speedup_n_jobs=None,
            max_n_jobs=None,
            max_duration_s=None,
            speedup_at_max_n_jobs=None,
            parallel_efficiency_at_peak=None,
            parallel_efficiency_at_max=None,
            slowdown_at_max=None,
            failed=True,
            timing_points=timing_points,
        )

    baseline = next((t for t in timings if t["n_jobs"] == 1), timings[0])
    baseline_duration_s = baseline["duration_s"]

    best = min(timings, key=lambda timing: timing["duration_s"])
    best_duration_s = best["duration_s"]
    best_n_jobs = best["n_jobs"]

    speedup_timings = [
        timing for timing in timings if timing.get("speedup") is not None
    ]
    if speedup_timings:
        peak = max(speedup_timings, key=lambda timing: timing["speedup"])
        peak_speedup = peak["speedup"]
        peak_speedup_n_jobs = peak["n_jobs"]
        peak_duration_s = peak["duration_s"]
    else:
        peak_speedup = None
        peak_speedup_n_jobs = None
        peak_duration_s = None

    max_n_jobs = max(timing["n_jobs"] for timing in timings)
    at_max = next(timing for timing in timings if timing["n_jobs"] == max_n_jobs)
    max_duration_s = at_max["duration_s"]
    speedup_at_max = at_max.get("speedup")
    if speedup_at_max is None and baseline_duration_s:
        speedup_at_max = baseline_duration_s / at_max["duration_s"]

    parallel_efficiency_at_peak = (
        peak_speedup / peak_speedup_n_jobs
        if peak_speedup is not None and peak_speedup_n_jobs
        else None
    )
    parallel_efficiency_at_max = (
        speedup_at_max / max_n_jobs
        if speedup_at_max is not None and max_n_jobs
        else None
    )
    slowdown_at_max = (
        at_max["duration_s"] / baseline_duration_s
        if baseline_duration_s
        else None
    )

    return RunAnalysis(
        run_id=record.get("run_id", ""),
        results_file=record.get("results_file", ""),
        hardware=hardware,
        setup=setup,
        distribution=distribution,
        blas=blas,
        baseline_duration_s=baseline_duration_s,
        best_duration_s=best_duration_s,
        best_n_jobs=best_n_jobs,
        peak_duration_s=peak_duration_s,
        peak_speedup=peak_speedup,
        peak_speedup_n_jobs=peak_speedup_n_jobs,
        max_n_jobs=max_n_jobs,
        max_duration_s=max_duration_s,
        speedup_at_max_n_jobs=speedup_at_max,
        parallel_efficiency_at_peak=parallel_efficiency_at_peak,
        parallel_efficiency_at_max=parallel_efficiency_at_max,
        slowdown_at_max=slowdown_at_max,
        failed=False,
        timing_points=timing_points,
    )


def load_results(results_dir: Path) -> list[dict]:
    records = []
    for path in sorted(results_dir.glob("*.json")):
        with path.open(encoding="utf-8") as file:
            records.append(json.load(file))
    return records


def setup_hardware_key(record: dict) -> tuple[HardwareKey, SetupKey]:
    return (hardware_key(record), setup_key(record))


def record_recency_key(record: dict) -> tuple[str, str]:
    timestamp = record.get("completed_at") or record.get("recorded_at") or ""
    return (timestamp, record.get("results_file", ""))


def dedupe_records(records: list[dict]) -> tuple[list[dict], int]:
    """Keep the most recent result for each hardware/setup combination."""
    latest: dict[tuple[HardwareKey, SetupKey], dict] = {}
    latest_recency: dict[tuple[HardwareKey, SetupKey], tuple[str, str]] = {}

    for record in records:
        key = setup_hardware_key(record)
        recency = record_recency_key(record)
        if key not in latest or recency > latest_recency[key]:
            latest[key] = record
            latest_recency[key] = recency

    deduped = list(latest.values())
    return deduped, len(records) - len(deduped)


def group_by_hardware(analyses: list[RunAnalysis]) -> dict[HardwareKey, list[RunAnalysis]]:
    grouped: dict[HardwareKey, list[RunAnalysis]] = {}
    for analysis in analyses:
        grouped.setdefault(analysis.hardware, []).append(analysis)
    return grouped


def fmt_seconds(value: float | None) -> str:
    if value is None:
        return "n/a"
    return f"{value:.2f}s"


def fmt_speedup(value: float | None) -> str:
    if value is None:
        return "n/a"
    return f"{value:.2f}x"


def duration_delta_pct(reference_s: float, candidate_s: float) -> float:
    return (reference_s - candidate_s) / reference_s * 100


def md_cell(value: object) -> str:
    return str(value).replace("|", "\\|")


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    if not rows:
        return "_No data._"
    lines = [
        "| " + " | ".join(md_cell(header) for header in headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(md_cell(cell) for cell in row) + " |")
    return "\n".join(lines)


def results_file_href(results_file: str, results_dir: Path) -> str:
    file_path = (results_dir / results_file).resolve()
    try:
        return file_path.relative_to(REPORT_ROOT.resolve()).as_posix()
    except ValueError:
        return file_path.as_posix()


def results_file_link(
    results_file: str,
    results_dir: Path,
    *,
    text: str,
) -> str:
    return f"[{text}]({results_file_href(results_file, results_dir)})"


def run_reference(run: RunAnalysis, results_dir: Path) -> str:
    return results_file_link(run.results_file, results_dir, text=run.run_id)


def gil_comparison_to_dict(comparison: GilComparison) -> dict:
    def run_summary(run: RunAnalysis | None) -> dict | None:
        if run is None:
            return None
        return analysis_to_dict(run)

    payload = {
        "stack_family": comparison.key.stack_family,
        "joblib_backend": comparison.key.joblib_backend,
        "gil": run_summary(comparison.gil_run),
        "freethreading": run_summary(comparison.freethreading_run),
    }

    gil = comparison.gil_run
    ft = comparison.freethreading_run
    if gil is not None and not gil.failed and ft is not None and not ft.failed:
        payload["deltas"] = {
            "baseline_duration_pct_no_gil_vs_gil": duration_delta_pct(
                gil.baseline_duration_s, ft.baseline_duration_s
            )
            if gil.baseline_duration_s and ft.baseline_duration_s
            else None,
            "best_duration_pct_no_gil_vs_gil": duration_delta_pct(
                gil.best_duration_s, ft.best_duration_s
            )
            if gil.best_duration_s and ft.best_duration_s
            else None,
            "peak_speedup_ratio_no_gil_vs_gil": (
                ft.peak_speedup / gil.peak_speedup
                if gil.peak_speedup and ft.peak_speedup
                else None
            ),
            "speedup_at_max_ratio_no_gil_vs_gil": (
                ft.speedup_at_max_n_jobs / gil.speedup_at_max_n_jobs
                if gil.speedup_at_max_n_jobs and ft.speedup_at_max_n_jobs
                else None
            ),
        }

    return payload


def fmt_timing_cell(
    duration_s: float | None,
    *,
    n_jobs: int,
    baseline_duration_s: float | None,
) -> str:
    if duration_s is None:
        return "n/a"
    if n_jobs == 1 or not baseline_duration_s:
        return fmt_seconds(duration_s)
    speedup = baseline_duration_s / duration_s
    return f"{fmt_seconds(duration_s)} ({fmt_speedup(speedup)})"


def fmt_timing_point_cell(
    point: TimingPoint | None,
    *,
    n_jobs: int,
    baseline_duration_s: float | None,
) -> str:
    if point is None:
        return fmt_timing_cell(
            None, n_jobs=n_jobs, baseline_duration_s=baseline_duration_s
        )
    if point.error == "interrupted":
        return "interrupted"
    if point.error is not None:
        return "failed"
    return fmt_timing_cell(
        point.duration_s,
        n_jobs=n_jobs,
        baseline_duration_s=baseline_duration_s,
    )


def measured_n_jobs_values(runs: list[RunAnalysis]) -> list[int]:
    return sorted({point.n_jobs for run in runs for point in run.timing_points})


def n_jobs_headers(n_jobs_values: list[int]) -> list[str]:
    return [f"`n_jobs={n_jobs}`" for n_jobs in n_jobs_values]


def timing_columns(
    run: RunAnalysis,
    n_jobs_values: list[int],
    *,
    bold_n_jobs: set[int] | None = None,
) -> list[str]:
    timings_by_n_jobs = {point.n_jobs: point for point in run.timing_points}
    bold_n_jobs = bold_n_jobs or set()
    columns = []
    for n_jobs in n_jobs_values:
        point = timings_by_n_jobs.get(n_jobs)
        cell = fmt_timing_point_cell(
            point,
            n_jobs=n_jobs,
            baseline_duration_s=run.baseline_duration_s,
        )
        if (
            n_jobs in bold_n_jobs
            and point is not None
            and point.error is None
            and point.duration_s is not None
        ):
            cell = f"**{cell}**"
        columns.append(cell)
    return columns


def pixi_environment_variant(pixi_environment: str | None) -> tuple[str, str] | None:
    if not pixi_environment:
        return None
    for variant, suffix in (("gil", "-gil"), ("freethreading", "-freethreading")):
        if pixi_environment.endswith(suffix):
            prefix = pixi_environment[: -len(suffix)]
            if prefix:
                return prefix, variant
    return None


def complete_pixi_environment_groups(
    runs: list[RunAnalysis],
) -> list[list[int]]:
    required_configurations = {
        ("gil", "loky"),
        ("gil", "threading"),
        ("freethreading", "loky"),
        ("freethreading", "threading"),
    }
    buckets: dict[
        tuple[HardwareKey, str], dict[tuple[str, str], int]
    ] = {}
    for index, run in enumerate(runs):
        if run.failed:
            continue
        variant = pixi_environment_variant(run.setup.pixi_environment)
        backend = run.setup.joblib_backend
        if variant is None or backend not in {"loky", "threading"}:
            continue
        prefix, variant_name = variant
        key = (run.hardware, prefix)
        buckets.setdefault(key, {})[(variant_name, backend)] = index

    return [
        sorted(variants[configuration] for configuration in required_configurations)
        for variants in buckets.values()
        if required_configurations <= variants.keys()
    ]


def fastest_group_bold_n_jobs(
    runs: list[RunAnalysis],
    n_jobs_values: list[int],
) -> dict[int, set[int]]:
    bold_by_run: dict[int, set[int]] = {}
    for group in complete_pixi_environment_groups(runs):
        winner: tuple[float, int, int] | None = None
        for row_index in group:
            timings_by_n_jobs = {
                point.n_jobs: point for point in runs[row_index].timing_points
            }
            for n_jobs in n_jobs_values:
                point = timings_by_n_jobs.get(n_jobs)
                if (
                    point is None
                    or point.error is not None
                    or point.duration_s is None
                ):
                    continue
                candidate = (point.duration_s, row_index, n_jobs)
                if winner is None or candidate < winner:
                    winner = candidate
        if winner is not None:
            _, row_index, n_jobs = winner
            bold_by_run.setdefault(row_index, set()).add(n_jobs)
    return bold_by_run


def report_full_results_table(
    runs: list[RunAnalysis],
    results_dir: Path,
) -> list[str]:
    ordered_runs = sorted(runs, key=lambda item: item.sort_key)
    if not ordered_runs:
        return []

    n_jobs_values = measured_n_jobs_values(ordered_runs)
    bold_by_run = fastest_group_bold_n_jobs(ordered_runs, n_jobs_values)
    rows = [
        [
            *run_config_columns(run),
            *timing_columns(
                run,
                n_jobs_values,
                bold_n_jobs=bold_by_run.get(index, set()),
            ),
            run_reference(run, results_dir),
        ]
        for index, run in enumerate(ordered_runs)
    ]

    return [
        "#### All runs",
        "",
        md_table(
            [
                *RUN_CONFIG_HEADERS,
                *n_jobs_headers(n_jobs_values),
                "Run",
            ],
            rows,
        ),
        "",
    ]


def md_details(summary: str, body_lines: list[str]) -> list[str]:
    if not body_lines:
        return []
    return [
        "<details>",
        f"<summary>{summary}</summary>",
        "",
        *body_lines,
        "",
        "</details>",
        "",
    ]


def report_hardware(
    hardware: HardwareKey,
    runs: list[RunAnalysis],
    *,
    results_dir: Path,
) -> list[str]:
    successful = [run for run in runs if not run.failed]
    failed = [run for run in runs if run.failed]

    lines = [
        f"### {hardware.label()}",
        "",
        f"Runs: {len(runs)} total, {len(successful)} successful, {len(failed)} failed",
        "",
    ]

    if not successful:
        lines.append("No successful runs for this hardware.")
        lines.append("")

    details_body = report_full_results_table(runs, results_dir)
    if details_body:
        lines.extend(
            md_details(
                "Full results",
                details_body,
            )
        )

    if failed:
        lines.extend(
            [
                "#### Failed setups",
                "",
                md_table(
                    [*RUN_CONFIG_HEADERS, "Results file"],
                    [[*run_config_columns(run), results_file_link(
                        run.results_file, results_dir, text=run.results_file
                    )] for run in failed],
                ),
                "",
            ]
        )

    return lines


def analysis_to_dict(analysis: RunAnalysis) -> dict:
    return {
        "run_id": analysis.run_id,
        "results_file": analysis.results_file,
        "hardware": {
            "model": analysis.hardware.model,
            "architecture": analysis.hardware.architecture,
            "logical_cores": analysis.hardware.logical_cores,
        },
        "setup": {
            "pixi_environment": analysis.setup.pixi_environment,
            "joblib_backend": analysis.setup.joblib_backend,
            "gil_enabled": analysis.setup.gil_enabled,
        },
        "distribution": analysis.distribution,
        "blas": {
            "implementation": analysis.blas.implementation,
            "openblas_coretype": analysis.blas.openblas_coretype,
            "threading_layer": analysis.blas.threading_layer,
            "label": analysis.blas.label(),
        },
        "baseline_duration_s": analysis.baseline_duration_s,
        "best_duration_s": analysis.best_duration_s,
        "best_n_jobs": analysis.best_n_jobs,
        "peak_duration_s": analysis.peak_duration_s,
        "peak_speedup": analysis.peak_speedup,
        "peak_speedup_n_jobs": analysis.peak_speedup_n_jobs,
        "max_n_jobs": analysis.max_n_jobs,
        "max_duration_s": analysis.max_duration_s,
        "speedup_at_max_n_jobs": analysis.speedup_at_max_n_jobs,
        "parallel_efficiency_at_peak": analysis.parallel_efficiency_at_peak,
        "parallel_efficiency_at_max": analysis.parallel_efficiency_at_max,
        "slowdown_at_max": analysis.slowdown_at_max,
        "failed": analysis.failed,
    }


def report_path(path: Path) -> str:
    try:
        return path.resolve().relative_to(REPORT_ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def report_pipeline(title: str, records: list[dict], results_dir: Path) -> list[str]:
    deduped, duplicates_skipped = dedupe_records(records)
    grouped = group_by_hardware([analyze_record(record) for record in deduped])

    loaded_message = (
        f"Loaded {len(records)} result file(s) from `{report_path(results_dir)}`"
    )
    if duplicates_skipped:
        loaded_message += (
            f", kept {len(deduped)} after deduplicating "
            f"{duplicates_skipped} older run(s) with the same hardware/setup"
        )

    lines = [f"## {title}", "", f"{loaded_message}.", ""]
    for hardware in sorted(grouped, key=lambda key: key.label()):
        lines.extend(
            report_hardware(hardware, grouped[hardware], results_dir=results_dir)
        )
    return lines


def pipeline_to_dict(records: list[dict]) -> dict:
    deduped, _ = dedupe_records(records)
    grouped = group_by_hardware([analyze_record(record) for record in deduped])
    return {
        hardware.label(): {
            "runs": [
                analysis_to_dict(analysis)
                for analysis in sorted(runs, key=lambda run: run.sort_key)
            ],
            "gil_comparisons": [
                gil_comparison_to_dict(comparison)
                for comparison in group_gil_comparisons(runs)
            ],
        }
        for hardware, runs in grouped.items()
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Analyze the tuning results of all pipelines by runtime/hardware setup."
        )
    )
    parser.add_argument(
        "--results-root",
        type=Path,
        default=RESULTS_ROOT,
        help=(
            "Directory containing one subfolder of benchmark JSON files per "
            f"pipeline (default: {RESULTS_ROOT})"
        ),
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON instead of a markdown report.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Write the markdown report to this file instead of stdout.",
    )
    args = parser.parse_args(argv)

    records_by_pipeline = {}
    for pipeline in PIPELINES:
        records = load_results(args.results_root / pipeline)
        if records:
            records_by_pipeline[pipeline] = records
        else:
            print(
                f"No JSON results found in {args.results_root / pipeline}",
                file=sys.stderr,
            )
    if not records_by_pipeline:
        return 1

    if args.json:
        payload = {
            pipeline: pipeline_to_dict(records)
            for pipeline, records in records_by_pipeline.items()
        }
        json.dump(payload, sys.stdout, indent=2, sort_keys=True)
        sys.stdout.write("\n")
        return 0

    report_lines = [
        "# Pipeline tuning results",
        "",
        "Speedups (in parentheses) are relative to `n_jobs=1`. The bold cell marks "
        "the single fastest absolute duration within each four-row GIL/free-threading "
        "× Joblib-backend group.",
        "",
    ]
    for pipeline, records in records_by_pipeline.items():
        report_lines.extend(
            report_pipeline(PIPELINES[pipeline], records, args.results_root / pipeline)
        )
    report = "\n".join(report_lines) + "\n"
    if args.output:
        args.output.write_text(report, encoding="utf-8")
    else:
        print(report, end="")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
