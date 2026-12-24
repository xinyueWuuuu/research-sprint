"""Summarize one metric for paired runs, separately for each condition."""

import argparse
import csv
import json
import math
from statistics import fmean, median, stdev


def summarize(stream, direction):
    reader = csv.DictReader(stream)
    required = {"condition", "unit", "baseline", "variant"}
    if not reader.fieldnames or not required.issubset(reader.fieldnames):
        raise ValueError("CSV needs condition,unit,baseline,variant")
    if len(set(reader.fieldnames)) != len(reader.fieldnames):
        raise ValueError("duplicate column names")
    groups = {}
    sign = 1 if direction == "higher" else -1
    for row in reader:
        line = reader.line_num
        if None in row or any(not (row[k] or "").strip() for k in required):
            raise ValueError(f"line {line}: malformed or incomplete pair")
        condition, unit = row["condition"].strip(), row["unit"].strip()
        group = groups.setdefault(condition, {})
        if unit in group:
            raise ValueError(f"line {line}: repeated unit {unit!r} in {condition!r}")
        try:
            a, b = float(row["baseline"]), float(row["variant"])
        except ValueError as exc:
            raise ValueError(f"line {line}: expected numeric scores") from exc
        gain = sign * (b - a)
        if not all(map(math.isfinite, (a, b, gain))):
            raise ValueError(f"line {line}: non-finite score or difference")
        group[unit] = a, b, gain
    if not groups:
        raise ValueError("no paired observations")

    result = {}
    for condition, group in groups.items():
        base, variant, gains = zip(*group.values())
        result[condition] = {
            "pairs": len(gains),
            "baseline_mean": fmean(base),
            "variant_mean": fmean(variant),
            "gain_mean": fmean(gains),
            "gain_median": median(gains),
            "gain_sd": stdev(gains) if len(gains) > 1 else None,
            "wins": sum(g > 0 for g in gains),
            "ties": gains.count(0),
            "losses": sum(g < 0 for g in gains),
        }
    return {"better": direction, "conditions": result}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    parser.add_argument("--better", choices=("higher", "lower"), required=True)
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as source:
            report = summarize(source, args.better)
        print(json.dumps(report, indent=2, allow_nan=False))
    except (OSError, ValueError, csv.Error, OverflowError) as error:
        parser.error(str(error))
