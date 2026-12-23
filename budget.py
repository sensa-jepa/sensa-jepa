"""Compute goal attainment at fractions of the action budget, one run at a time."""

import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
from urllib.request import urlopen


SOURCE = (
    "https://raw.githubusercontent.com/sensa-jepa/sensa-visual-planning/"
    "3bde0f883d78c97855048bf24b1d076b557d2a79/episodes.csv"
)
SHA256 = "75ca000963e09f2f935a7a41cfcc66a0a414ee733148133d87a169aee0063674"
ENVIRONMENTS = {
    "ant": "Visual AntMaze",
    "pusht": "Push-T",
    "fourroom": "FourRoom Distractors",
    "cube": "OGBench Cube",
}


def published():
    """Only this explicitly selected input makes a network request."""
    with urlopen(SOURCE, timeout=30) as response:
        raw = response.read(1_000_000)
    if hashlib.sha256(raw).hexdigest() != SHA256:
        raise ValueError("Published CSV does not match the pinned study")
    return raw


def first_step(success, step, budget):
    if budget <= 0 or success not in (0, 1):
        raise ValueError("Expected a positive budget and a binary success flag")
    missing = step in (None, "") or (isinstance(step, float) and math.isnan(step))
    if not success and missing:
        return None
    if not success or isinstance(step, bool) or not isinstance(step, (int, float)):
        raise ValueError("First success and outcome disagree")
    if not 1 <= step <= budget or step != int(step):
        raise ValueError("First success must be a one-based step within the budget")
    return int(step)


def csv_runs(raw):
    """Read binary event strings or a single live evaluator export."""
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
    fields = reader.fieldnames or []
    events = "termination" in fields
    needed = {"seed", "task", "first"} | (
        {"test", "termination"} if events else {"success", "budget"}
    )
    if not needed.issubset(fields) or len(fields) != len(set(fields)):
        raise ValueError("Unrecognized episode CSV header")
    seen = set()
    for row in reader:
        if None in row or None in row.values():
            raise ValueError(f"Malformed CSV row {reader.line_num}")
        key = row["test"] if events else "run"
        if events and key not in ENVIRONMENTS:
            raise ValueError(f"Unknown study environment on row {reader.line_num}")
        pair = key, int(row["seed"]), int(row["task"])
        if pair in seen:
            raise ValueError(f"Duplicate episode on row {reader.line_num}")
        seen.add(pair)
        step = int(row["first"]) if row["first"] else None
        if events:
            flags = row["termination"]
            if not flags or set(flags) - {"0", "1"}:
                raise ValueError(f"Invalid event string on row {reader.line_num}")
            first = flags.find("1") + 1 or None
            if first != step:
                raise ValueError(f"First success mismatch on row {reader.line_num}")
            yield ENVIRONMENTS[key], len(flags), first
        else:
            budget = int(row["budget"])
            yield "Run", budget, first_step(int(row["success"]), step, budget)


def evaluator_run(path, budget):
    """Load per-episode arrays from an H-JEPA evaluation."""
    if not budget or budget < 1:
        raise ValueError("Supply the evaluator's action limit with --budget")
    text = path.read_text(encoding="utf-8-sig")
    if path.suffix.lower() == ".json":
        data = json.loads(text)
    else:
        try:
            import yaml
        except ImportError:
            raise ValueError("Reading YAML requires PyYAML") from None
        try:
            data = yaml.safe_load(text)
        except yaml.YAMLError:
            raise ValueError("Invalid metrics YAML") from None
    if not isinstance(data, dict):
        raise ValueError("Expected a metrics mapping")
    flags, steps = data.get("episode_successes"), data.get("steps_to_success")
    if (
        not isinstance(flags, list)
        or not isinstance(steps, list)
        or len(flags) != len(steps)
    ):
        raise ValueError(
            "Expected equally sized episode_successes and steps_to_success arrays"
        )
    for flag, step in zip(flags, steps):
        yield "Run", budget, first_step(flag, step, budget)


def report(records, cutoffs):
    """Count episodes reaching the goal by each inclusive integer deadline."""
    groups = {}
    for name, budget, step in records:
        if name in groups and groups[name][0] != budget:
            raise ValueError("Inconsistent budgets within one environment")
        groups.setdefault(name, (budget, []))[1].append(step)
    if not groups:
        raise ValueError("Empty evaluation")
    if not cutoffs or not all(1 <= c <= 100 for c in cutoffs):
        raise ValueError("Use whole percentages from 1 through 100")
    cutoffs = sorted(set(cutoffs))
    rows = [["Environment", "Actions", "Episodes", *(f"By {c}%" for c in cutoffs)]]
    rows.append(["---"] + ["---:"] * (len(rows[0]) - 1))
    totals = [0] * len(cutoffs)
    count = 0

    def rates(hits, n):
        return [f"{k} ({k / n:.1%})" for k in hits]

    for name, (budget, steps) in groups.items():
        hits = [
            sum(t is not None and 100 * t <= c * budget for t in steps) for c in cutoffs
        ]
        rows.append([name, budget, len(steps), *rates(hits, len(steps))])
        count += len(steps)
        totals = [a + b for a, b in zip(totals, hits)]
    if len(groups) > 1:
        rows.append(["All episodes", "varies", count, *rates(totals, count)])
    return "\n".join("| " + " | ".join(map(str, row)) + " |" for row in rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument(
        "--published",
        action="store_true",
        help="Download and check the SenSa study CSV",
    )
    source.add_argument("--file", type=Path, help="Local CSV, YAML or JSON file")
    parser.add_argument("--budget", type=int, help="Action limit for YAML or JSON")
    parser.add_argument(
        "--at",
        nargs="+",
        type=int,
        default=[25, 50, 75, 100],
        help="Budget percentages",
    )
    args = parser.parse_args()
    try:
        if args.published or args.file.suffix.lower() == ".csv":
            if args.budget is not None:
                parser.error("CSV budgets come from each record")
            records = csv_runs(
                published() if args.published else args.file.read_bytes()
            )
        elif args.file.suffix.lower() in {".yaml", ".yml", ".json"}:
            records = evaluator_run(args.file, args.budget)
        else:
            parser.error("Use an episode CSV or a metrics YAML or JSON file")
        print(report(records, args.at))
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
