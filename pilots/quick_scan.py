"""Local blinded scorecard. Run with Python 3.10+ and keep participant data outside Git."""

import argparse
import csv
import json
import secrets
from pathlib import Path


def pairs():
    return [f"S{i:02}-{j}" for i in range(1, 11) for j in (1, 2)]


def create(folder):
    folder.mkdir(exist_ok=False)
    order = ["A", "B"] * 10
    secrets.SystemRandom().shuffle(order)
    key = dict(zip(pairs(), order, strict=True))
    (folder / "facilitator.json").write_text(json.dumps(key, indent=2))
    with (folder / "pairs.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "pair",
                "winner",
                "errors_A",
                "errors_B",
                "seconds_A",
                "seconds_B",
                "useful_A",
                "useful_B",
            ]
        )
        for pair in pairs():
            writer.writerow([pair] + [""] * 7)
    with (folder / "followup.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["seller", "changed_decision", "unprompted_week_two"])
        for i in range(1, 11):
            writer.writerow([f"S{i:02}", "", ""])


def rows(file, field, expected):
    with file.open(newline="") as f:
        data = list(csv.DictReader(f))
    if sorted(r[field] for r in data) != sorted(expected):
        raise ValueError(f"Missing, duplicate or unexpected IDs in {file.name}")
    return data


def binary(value):
    if value not in {"0", "1"}:
        raise ValueError(
            "Use 0 or 1 for outcome fields. Keep missing outcomes blank until follow-up is complete."
        )
    return int(value)


def score(folder):
    key = json.loads((folder / "facilitator.json").read_text())
    if (
        sorted(key) != sorted(pairs())
        or sorted(key.values()) != ["A"] * 10 + ["B"] * 10
    ):
        raise ValueError("Invalid assignment key")
    wins = errors = baseline_errors = 0
    fast = set()
    for row in rows(folder / "pairs.csv", "pair", pairs()):
        if row["winner"] not in {"A", "B", "tie"}:
            raise ValueError("Missing or invalid preference. Use A, B or tie.")
        scan = key[row["pair"]]
        wins += row["winner"] == scan
        for side in ("A", "B"):
            count = int(row["errors_" + side])
            seconds = int(row["seconds_" + side])
            helpful = binary(row["useful_" + side])
            if count < 0 or seconds <= 0:
                raise ValueError(
                    "Record nonnegative error counts and positive completion times"
                )
            if side == scan:
                errors += count
                if helpful and seconds <= 300 and row["pair"].endswith("-1"):
                    fast.add(row["pair"][:3])
            else:
                baseline_errors += count
    followup = rows(folder / "followup.csv", "seller", {p[:3] for p in pairs()})
    changed = sum(binary(r["changed_decision"]) for r in followup)
    repeats = sum(binary(r["unprompted_week_two"]) for r in followup)
    return {
        "preferred_pairs": wins,
        "scan_errors": errors,
        "baseline_errors": baseline_errors,
        "first_useful_in_five_minutes": len(fast),
        "changed_decisions": changed,
        "repeat_sellers": repeats,
        "advance_to_review": wins >= 15
        and errors <= baseline_errors
        and len(fast) >= 7
        and changed >= 3
        and repeats >= 4,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("create", "score"))
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    if args.action == "create":
        create(args.folder)
    else:
        print(json.dumps(score(args.folder), indent=2))
