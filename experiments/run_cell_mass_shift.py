"""Freeze cell-mass forecasts before opening held-out population snapshots.

Each input CSV has the columns replicate_id,cell_id,mass_pg. Use globally
distinct biological replicate IDs across samples. See docs/paper.md, §3.4 and §6.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from pathlib import Path

import numpy as np
from scipy.stats import wasserstein_distance


PILOT_DESIGN = (Path(__file__).resolve().parents[1] / "data" / "cell-mass-shift" /
                "2026-11-28" / "odermatt-calibration-design.json")
YEAST_FORECAST = (Path(__file__).resolve().parents[1] / "results" / "cell-mass-shift-2026-11-28" /
                  "odermatt-calibration.json")
# Published at revision 339c7c8, before receipt of an independent census.
YEAST_FORECAST_SHA256 = "94e76df52c23ed3e00420ac921a79d7000ac6f0ce3419faeabf440643a5fb5b0"
BASELINE_TV_LIMIT = 0.10


def read_masses(path):
    """Read one positive additive mass per cell, retaining biological replicates."""
    data = path.read_bytes()
    reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig")))
    columns = ["replicate_id", "cell_id", "mass_pg"]
    if sorted(reader.fieldnames or []) != sorted(columns):
        raise ValueError(f"{path} must contain exactly {', '.join(columns)}")
    groups = {}
    seen = set()
    for line, row in enumerate(reader, 2):
        if None in row or any(not (row[k] or "").strip() for k in columns):
            raise ValueError(f"Missing or extra field at {path}:{line}")
        replicate = row["replicate_id"].strip()
        cell = (replicate, row["cell_id"].strip())
        mass = float(row["mass_pg"])
        if cell in seen or not np.isfinite(mass) or mass <= 0:
            raise ValueError(f"Repeated cell or invalid mass at {path}:{line}")
        seen.add(cell)
        groups.setdefault(replicate, []).append(mass)
    if not groups:
        raise ValueError(f"No cells in {path}")
    groups = {k: np.asarray(v) for k, v in groups.items()}
    receipt = {"sha256": hashlib.sha256(data).hexdigest(),
               "cells_per_replicate": {k: len(v) for k, v in groups.items()}}
    return groups, receipt


def check_edges(edges):
    edges = np.asarray(edges, dtype=float)
    if (edges.ndim != 1 or edges.size < 2 or not np.isfinite(edges).all()
            or np.any(edges <= 0)
            or not np.allclose(np.diff(np.log2(edges)), 1, rtol=0, atol=1e-12)):
        raise ValueError("Supply at least two positive, finite, successive doubling edges")
    return edges


def birth_shares(masses, edges):
    """Integrate H(x) d(log2 x) exactly for an empirical chronological birth law.

    Each birth b contributes unit density on [log2(b), log2(b)+1).
    Its mass share below an edge is the length of the interval below that edge.
    Differencing the averaged cumulative shares includes both exterior bins.
    """
    log_birth = np.log2(masses)
    below = [np.mean(np.clip(edge - log_birth, 0, 1)) for edge in np.log2(edges)]
    return np.diff([0., *below, 1.])


def yeast_calibration(design_path):
    """Read only the relative birth times and dry mass at birth from the published trajectories."""
    from openpyxl import load_workbook

    design_bytes = design_path.read_bytes()
    design = json.loads(design_bytes)
    source = design_path.parent / design["workbook_file"]
    checksum = hashlib.sha256(source.read_bytes()).hexdigest()
    if checksum != design["workbook_sha256"]:
        raise ValueError("Yeast workbook differs from the recorded calibration source")
    workbook = load_workbook(source, read_only=True, data_only=True)
    try:
        sheet = workbook[design["worksheet"]]
        if (sheet.max_column != design["n_trajectories"]
                or sheet.cell(design["relative_time_header_row"], 1).value != "Relative cell cycle time"
                or sheet.cell(design["dry_mass_header_row"], 1).value != "Mass (pg)"):
            raise ValueError("Unexpected trajectory count or measurement headers")
        time_row = design["birth_relative_time_row"]
        mass_row = design["birth_dry_mass_row"]
        times = next(sheet.iter_rows(min_row=time_row, max_row=time_row, values_only=True))
        values = next(sheet.iter_rows(min_row=mass_row, max_row=mass_row, values_only=True))
    finally:
        workbook.close()
    masses = np.asarray(values, dtype=float)
    if any(t != 0 for t in times) or not np.isfinite(masses).all() or np.any(masses <= 0):
        raise ValueError("Expected a positive dry mass at relative time zero for every published cell")
    edges = check_edges(design["edges_pg"])
    return {
        "study": design["article_doi"],
        "scope": "Single-condition calibration using complete cycles of unknown sampling weights",
        "design_sha256": hashlib.sha256(design_bytes).hexdigest(),
        "workbook_sha256": checksum,
        "births": len(masses),
        "birth_mass_pg": {"minimum": float(masses.min()), "median": float(np.median(masses)),
                          "maximum": float(masses.max())},
        "edges_pg": edges.tolist(),
        "baseline_predicted_mass_shares_including_tails": birth_shares(masses, edges).tolist(),
        "hypothetical_double_birth_mass_shares_including_tails": birth_shares(2 * masses, edges).tolist(),
    }


def snapshot_shares(masses, edges):
    """Fraction of total snapshot mass in each half-open bin (including tails)."""
    bins = np.searchsorted(edges, masses, side="right")
    weights = masses / masses.max()
    sums = np.bincount(bins, weights=weights, minlength=len(edges) + 1)
    return sums / sums.sum()


def yeast_terminal_check(design_path):
    """Compare the last measured masses with the previously specified doubled-birth law."""
    from openpyxl import load_workbook

    design = json.loads(design_path.read_bytes())
    baseline = yeast_calibration(design_path)
    book = load_workbook(design_path.parent / design["workbook_file"], read_only=True, data_only=True)
    try:
        sheet = book[design["worksheet"]]
        def block(first, last):
            rows = sheet.iter_rows(min_row=first, max_row=last, values_only=True)
            return np.asarray(list(rows), dtype=float).T

        times = block(design["birth_relative_time_row"], 40)
        masses = block(design["birth_dry_mass_row"], 160)
    finally:
        book.close()
    terminal = []
    for time, mass in zip(times, masses, strict=True):
        keep = np.isfinite(time)
        if (not np.array_equal(keep, np.isfinite(mass)) or np.any(mass[keep] <= 0)
                or time[keep][0] != 0 or time[keep][-1] != 1 or np.any(np.diff(time[keep]) <= 0)):
            raise ValueError("Incomplete or misaligned time and dry mass in a published trajectory")
        terminal.append(mass[keep][-1])
    median_end = float(np.median(terminal))
    protocol = design_path.with_name("terminal-mass-check.md")
    return {
        "workbook_sha256": baseline["workbook_sha256"],
        "protocol_sha256": hashlib.sha256(protocol.read_bytes()).hexdigest(),
        "complete_cycles": len(terminal),
        "measurement": "Final frame before daughter separation",
        "median_terminal_mass_pg": median_end,
        "twice_median_birth_mass_pg": 2 * baseline["birth_mass_pg"]["median"],
        "ratio_of_terminal_to_doubled_birth_medians": median_end / (2 * baseline["birth_mass_pg"]["median"]),
        "terminal_vs_twice_birth_wasserstein_octaves": float(
            wasserstein_distance(np.log2(terminal), np.log2(masses[:, 0]) + 1)),
    }


def mean_profile(groups, edges, profile):
    return np.mean([profile(masses, edges) for masses in groups.values()], axis=0).tolist()


def check_independence(receipts):
    used = set()
    for receipt in receipts:
        ids = set(receipt["cells_per_replicate"])
        if used & ids:
            raise ValueError("A biological replicate ID occurs in more than one sample")
        used.update(ids)


def total_variation(first, second):
    return float(0.5 * np.abs(np.subtract(first, second)).sum())


def score_yeast_baseline(snapshot_a):
    """Score census biomass against the published forecast, weighting cultures equally."""
    data = YEAST_FORECAST.read_bytes()
    if hashlib.sha256(data).hexdigest() != YEAST_FORECAST_SHA256:
        raise ValueError("Yeast forecast differs from the published calibration")
    forecast = json.loads(data)
    edges = check_edges(forecast["edges_pg"])
    expected = forecast["baseline_predicted_mass_shares_including_tails"]
    groups, receipt = read_masses(snapshot_a)
    replicates = {}
    for replicate, masses in groups.items():
        observed = snapshot_shares(masses, edges)
        replicates[replicate] = {"observed": observed.tolist(), "tv": total_variation(observed, expected)}
    mean = np.mean([r["observed"] for r in replicates.values()], axis=0)
    error = total_variation(mean, expected)
    return {
        "scope": "Numerical comparison of baseline biomass shares per dry-mass doubling",
        "forecast_sha256": YEAST_FORECAST_SHA256,
        "snapshot_a": receipt,
        "edges_pg": edges.tolist(),
        "predicted": expected,
        "replicates": replicates,
        "mean_observed": mean.tolist(),
        "baseline_prediction_tv": error,
        "baseline_tv_limit": BASELINE_TV_LIMIT,
        "baseline_within_tolerance": error <= BASELINE_TV_LIMIT,
    }


def birth_doubling_distance(a, b):
    """Earth mover distance between log2(2 B_A) and log2(B_B), weighting cultures equally."""
    def log_sample(groups):
        values = list(groups.values())
        weights = np.concatenate([np.full(len(v), 1 / (len(v) * len(values))) for v in values])
        return np.log2(np.concatenate(values)), weights

    first, first_weights = log_sample(a)
    second, second_weights = log_sample(b)
    return float(wasserstein_distance(first + 1, second, first_weights, second_weights))


def freeze(edges, births_a, births_b, snapshot_a):
    """A and B births calibrate the model. Only the baseline snapshot is accessible."""
    edges = check_edges(edges)
    a, ra = read_masses(births_a)
    b, rb = read_masses(births_b)
    baseline, rs = read_masses(snapshot_a)
    inputs = {"births_a": ra, "births_b": rb, "snapshot_a": rs}
    check_independence(inputs.values())
    prediction_a = mean_profile(a, edges, birth_shares)
    persistence = mean_profile(baseline, edges, snapshot_shares)
    # Re-bin the raw baseline so mass in either exterior bin can cross an edge.
    doubled = mean_profile(baseline, edges / 2, snapshot_shares)
    distance = birth_doubling_distance(a, b)
    baseline_error = total_variation(prediction_a, persistence)
    separation = total_variation(doubled, persistence)
    return {
        "edges_pg": edges.tolist(),
        "inputs": inputs,
        "birth_doubling_distance_octaves": distance,
        "birth_prediction_a": prediction_a,
        "baseline_prediction_tv": baseline_error,
        "doubled_vs_persistence_tv": separation,
        "planned_numerical_gates_met": distance <= 0.05 and baseline_error <= BASELINE_TV_LIMIT and separation >= 0.25,
        "forecasts_b": {
            "birth_prediction": mean_profile(b, edges, birth_shares),
            "baseline_doubled": doubled,
            "persistence": persistence,
        },
    }


def score(forecast, snapshot_b):
    edges = check_edges(forecast["edges_pg"])
    groups, receipt = read_masses(snapshot_b)
    check_independence([*forecast["inputs"].values(), receipt])
    estimates = forecast["forecasts_b"]
    results = {}
    for replicate, masses in groups.items():
        observed = snapshot_shares(masses, edges)
        errors = {key: total_variation(observed, profile) for key, profile in estimates.items()}
        gains = {key: errors["persistence"] - value for key, value in errors.items() if key != "persistence"}
        results[replicate] = {
            "observed": observed.tolist(), "tv": errors,
            "tv_gain_over_persistence": gains,
            "within_tolerance_and_beats_persistence": all(errors[key] <= 0.10 and gain >= 0.05
                                                          for key, gain in gains.items()),
        }
    passed = sum(r["within_tolerance_and_beats_persistence"] for r in results.values())
    return {"snapshot_b": receipt, "replicates": results,
            "cultures_within_tolerance_and_beating_persistence": passed,
            "planned_numerical_criterion_met":
                forecast["planned_numerical_gates_met"] and len(results) == 8 and passed >= 7,
            "mean_replicate_tv": {key: float(np.mean([r["tv"][key] for r in results.values()]))
                                  for key in estimates}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    stages = parser.add_subparsers(dest="stage", required=True)
    pilot = stages.add_parser("yeast-calibration", help="Replay the published one-condition yeast pilot")
    terminal = stages.add_parser("yeast-terminal-check", help="Check the pre-division mass distribution")
    for stage in (pilot, terminal):
        stage.add_argument("--output", type=Path, help="Write a new JSON file (default: stdout)")
    baseline = stages.add_parser("score-yeast-baseline", help="Score an independent census against the published yeast baseline")
    baseline.add_argument("--snapshot-a", type=Path, required=True)
    fit = stages.add_parser("freeze", help="Write predictions before obtaining B snapshots")
    fit.add_argument("--edges-pg", type=float, nargs="+", required=True)
    for flag in ("--births-a", "--births-b", "--snapshot-a"):
        fit.add_argument(flag, type=Path, required=True)
    evaluate = stages.add_parser("score", help="Score frozen forecasts on independent B snapshots")
    evaluate.add_argument("--forecast", type=Path, required=True)
    evaluate.add_argument("--forecast-sha256", required=True, help="Digest recorded at freeze")
    evaluate.add_argument("--snapshot-b", type=Path, required=True)
    for stage in (baseline, fit, evaluate):
        stage.add_argument("--output", type=Path, required=True, help="New JSON file")
    args = parser.parse_args()
    if args.stage == "yeast-calibration":
        result = yeast_calibration(PILOT_DESIGN)
    elif args.stage == "yeast-terminal-check":
        result = yeast_terminal_check(PILOT_DESIGN)
    elif args.stage == "score-yeast-baseline":
        result = score_yeast_baseline(args.snapshot_a)
    elif args.stage == "freeze":
        result = freeze(args.edges_pg, args.births_a, args.births_b, args.snapshot_a)
    else:
        data = args.forecast.read_bytes()
        if hashlib.sha256(data).hexdigest() != args.forecast_sha256:
            parser.error("Forecast digest differs from the recorded freeze")
        result = score(json.loads(data), args.snapshot_b)
        result["forecast_sha256"] = args.forecast_sha256
    payload = (json.dumps(result, indent=2, sort_keys=True, allow_nan=False) + "\n").encode()
    if args.output is None:
        print(payload.decode(), end="")
        return
    with args.output.open("xb") as handle:
        handle.write(payload)
    print(hashlib.sha256(payload).hexdigest(), args.output)


if __name__ == "__main__":
    main()
