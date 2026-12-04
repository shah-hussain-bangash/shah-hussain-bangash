"""Calculate publishable aggregates from a separately approved Zenith pilot export."""

import argparse
from datetime import date
from decimal import Decimal, InvalidOperation
from math import ceil, isfinite
import json
from pathlib import Path
from statistics import median


ORDER = {"manual_first", "assisted_first"}


def count(value):
    if type(value) is not int or value < 0:
        raise ValueError("Expected a nonnegative integer count.")
    return value


def samples(values):
    if not isinstance(values, list) or any(
        type(v) not in (int, float) or not isfinite(v) or v < 0 for v in values
    ):
        raise ValueError("Expected a list of finite, nonnegative durations.")
    return values


def quantiles(values):
    if not values:
        return {"sample_count": 0, "median": None, "p95": None}
    ordered = sorted(values)
    return {"sample_count": len(ordered), "median": round(median(ordered), 3),
            "p95": round(ordered[ceil(len(ordered) * 0.95) - 1], 3)}


def window(entry):
    start, end = date.fromisoformat(entry["start"]), date.fromisoformat(entry["end"])
    if end < start:
        raise ValueError("Reporting window ends before it starts.")
    operators = count(entry["active_operators"])
    completed = count(entry["completed_queries"])
    failed = count(entry["failed_queries"])
    latency = samples(entry["successful_gateway_latency_ms"])
    if len(latency) > completed:
        raise ValueError("Usage and latency sample counts do not reconcile.")
    triage = samples(entry["connection_triage_seconds"])
    cost_entry = entry["cost"]
    cost = None
    if cost_entry is not None:
        if cost_entry["currency"] not in ("AED", "USD") or cost_entry["basis"] not in (
            "model", "platform", "model_and_platform"
        ):
            raise ValueError("Unsupported measured cost currency or reporting basis.")
        try:
            amount = Decimal(cost_entry["amount"])
        except (InvalidOperation, TypeError):
            raise ValueError("Invalid measured cost.") from None
        if not amount.is_finite() or amount < 0:
            raise ValueError("Measured cost must be finite and nonnegative.")
        cost = {
            "currency": cost_entry["currency"], "basis": cost_entry["basis"],
            "measured_amount": str(amount),
            "per_completed_query": format(amount / completed, ".6f") if completed else None,
        }
    return {"start": start.isoformat(), "end": end.isoformat(),
            "days": (end - start).days + 1, "active_operators": operators,
            "completed_queries": completed, "failed_queries": failed,
            "gateway_latency_ms": quantiles(latency), "connection_triage_seconds": quantiles(triage),
            "cost": cost}


def paired_time(rows):
    if not isinstance(rows, list):
        raise ValueError("Matched tasks must be a list.")
    groups = {name: 0 for name in sorted(ORDER)}
    differences = []
    for row in rows:
        order = row["order"]
        if order not in ORDER:
            raise ValueError("Each matched task must record its task order.")
        if type(row["manual_correct"]) is not bool or type(row["assisted_correct"]) is not bool:
            raise ValueError("Each task needs independent Boolean correctness ratings.")
        manual = row["manual_seconds"]
        assisted = row["assisted_seconds"]
        samples([v for v in (manual, assisted) if v is not None])
        if manual is not None and assisted is not None and row["manual_correct"] and row["assisted_correct"]:
            groups[order] += 1
            differences.append(manual - assisted)
    return {
        "started_pairs": len(rows), "comparable_correct_pairs": len(differences),
        "excluded_pairs": len(rows) - len(differences), "included_task_order": groups,
        "observed_net_hours_saved": round(sum(differences) / 3600, 6) if differences else None,
        "median_seconds_saved_per_pair": round(median(differences), 3) if differences else None,
    }


def summarize(data):
    baseline = window(data["baseline"])
    pilot = window(data["pilot"])
    if baseline["end"] >= pilot["start"]:
        raise ValueError("Baseline must finish before the pilot window starts.")
    return {"baseline": baseline, "pilot": pilot,
            "same_window_length": baseline["days"] == pilot["days"],
            "paired_task_time": paired_time(data["paired_tasks"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("approved_export", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.approved_export.read_text(encoding="utf-8"))
        result = summarize(data)
    except (KeyError, TypeError, ValueError, InvalidOperation, OSError, OverflowError):
        parser.error("The export did not match the pilot protocol or its counts did not reconcile.")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
