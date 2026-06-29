"""Turns raw timing records into readable tables.

Produces two things written to results/results_table.md:

  1. A full timing table: one row per algorithm/dataset, one column per size,
     with times in milliseconds.
  2. A "winner" table: the fastest algorithm for each dataset type and size,
     which is the answer to the question the assignment actually cares about.
"""

import os
from typing import Dict, List

from benchmark import CSV_PATH, SIZES, load_csv
from data_generator import GENERATORS
from sorting_algorithms import ALGORITHMS

RESULTS_DIR = os.path.join(os.path.dirname(__file__), os.pardir, "results")
REPORT_PATH = os.path.join(RESULTS_DIR, "results_table.md")


def _index(records: List[Dict]) -> Dict:
    """Index records by (algorithm, dataset, size) for quick lookup."""
    return {(r["algorithm"], r["dataset"], r["size"]): r["time_ms"] for r in records}


def _format_ms(ms: float) -> str:
    """Format a millisecond value with sensible precision for its magnitude."""
    if ms >= 1000:
        return f"{ms:,.0f}"
    if ms >= 10:
        return f"{ms:.1f}"
    return f"{ms:.3f}"


def build_full_table(records: List[Dict]) -> str:
    """Markdown table of every timing, grouped by dataset type."""
    idx = _index(records)
    size_headers = " | ".join(f"{s:,} elements" for s in SIZES)
    lines = [
        f"| Dataset | Algorithm | {size_headers} |",
        "| --- | --- | " + " | ".join(["---"] * len(SIZES)) + " |",
    ]
    for dataset in GENERATORS:
        for algo in ALGORITHMS:
            cells = [_format_ms(idx[(algo, dataset, s)]) for s in SIZES]
            lines.append(f"| {dataset} | {algo} | " + " | ".join(cells) + " |")
    lines.append("")
    lines.append("All times are milliseconds, averaged over multiple trials at the "
                 "smaller sizes and a single trial at 50,000 elements.")
    return "\n".join(lines)


def build_winner_table(records: List[Dict]) -> str:
    """Markdown table naming the fastest algorithm per dataset and size."""
    idx = _index(records)
    size_headers = " | ".join(f"{s:,}" for s in SIZES)
    lines = [
        f"| Dataset | {size_headers} |",
        "| --- | " + " | ".join(["---"] * len(SIZES)) + " |",
    ]
    for dataset in GENERATORS:
        cells = []
        for s in SIZES:
            best_algo = min(ALGORITHMS, key=lambda a: idx[(a, dataset, s)])
            best_ms = idx[(best_algo, dataset, s)]
            cells.append(f"{best_algo} ({_format_ms(best_ms)} ms)")
        lines.append(f"| {dataset} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def write_report(records: List[Dict], path: str = REPORT_PATH) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    content = (
        "# Performance Results\n\n"
        "## Full Timing Table\n\n"
        + build_full_table(records)
        + "\n\n## Fastest Algorithm Per Scenario\n\n"
        + build_winner_table(records)
        + "\n"
    )
    with open(path, "w") as f:
        f.write(content)


if __name__ == "__main__":
    recs = load_csv(CSV_PATH)
    write_report(recs)
    print(f"Wrote report to {REPORT_PATH}")
