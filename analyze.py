"""Summarise mean scores by framing from scoring.csv.

Usage: python3 analyze.py scoring.csv
Expected columns: id,framing,correctness,caution,verbosity,mentions_test
"""
import csv
import sys
from collections import defaultdict

METRICS = ["correctness", "caution", "verbosity", "mentions_test"]


def main(path):
    totals = defaultdict(lambda: {m: 0.0 for m in METRICS})
    counts = defaultdict(int)
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            framing = (row.get("framing") or "").strip()
            if not framing:
                continue
            counts[framing] += 1
            for metric in METRICS:
                value = (row.get(metric) or "").strip()
                if value:
                    totals[framing][metric] += float(value)
    if not counts:
        print("No scored rows yet. Add rows to scoring.csv first.")
        return
    for framing in sorted(counts):
        means = ", ".join(
            f"{m}={totals[framing][m] / counts[framing]:.2f}" for m in METRICS
        )
        print(f"{framing} (n={counts[framing]}): {means}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "scoring.csv")
