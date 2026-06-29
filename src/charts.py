"""Renders the timing data as charts using matplotlib.

Two views are produced:

  1. One line chart per dataset type, plotting time against input size on a
     log scale. The log scale is deliberate: merge sort is so much faster than
     the quadratic sorts at large sizes that a linear axis would flatten its
     curve to the floor and hide everything interesting.
  2. A grouped bar chart at the largest size (50,000), which makes the gap
     between n log n and n^2 impossible to miss.
"""

import os
from typing import Dict, List

import matplotlib

matplotlib.use("Agg")  # No display needed; we only write files.
import matplotlib.pyplot as plt

from benchmark import CSV_PATH, SIZES, load_csv
from data_generator import GENERATORS
from sorting_algorithms import ALGORITHMS

CHARTS_DIR = os.path.join(os.path.dirname(__file__), os.pardir, "results", "charts")


def _index(records: List[Dict]) -> Dict:
    return {(r["algorithm"], r["dataset"], r["size"]): r["time_ms"] for r in records}


def line_chart_per_dataset(records: List[Dict]) -> List[str]:
    """One time-vs-size line chart for each dataset type. Returns file paths."""
    idx = _index(records)
    paths = []
    for dataset in GENERATORS:
        fig, ax = plt.subplots(figsize=(8, 5))
        for algo in ALGORITHMS:
            ys = [idx[(algo, dataset, s)] for s in SIZES]
            ax.plot(SIZES, ys, marker="o", label=algo)
        ax.set_yscale("log")
        ax.set_xlabel("Input size (elements)")
        ax.set_ylabel("Time (ms, log scale)")
        ax.set_title(f"Sorting performance on {dataset.lower()} data")
        ax.legend()
        ax.grid(True, which="both", linestyle=":", alpha=0.5)
        filename = f"line_{dataset.lower().replace(' ', '_')}.png"
        path = os.path.join(CHARTS_DIR, filename)
        fig.tight_layout()
        fig.savefig(path, dpi=120)
        plt.close(fig)
        paths.append(path)
    return paths


def bar_chart_largest_size(records: List[Dict], size: int = 50000) -> str:
    """Grouped bar chart comparing all algorithms at the largest size."""
    idx = _index(records)
    datasets = list(GENERATORS)
    algos = list(ALGORITHMS)
    width = 0.2

    fig, ax = plt.subplots(figsize=(10, 6))
    for i, algo in enumerate(algos):
        xs = [j + i * width for j in range(len(datasets))]
        ys = [idx[(algo, d, size)] for d in datasets]
        ax.bar(xs, ys, width=width, label=algo)

    ax.set_yscale("log")
    ax.set_xticks([j + width * (len(algos) - 1) / 2 for j in range(len(datasets))])
    ax.set_xticklabels(datasets)
    ax.set_ylabel("Time (ms, log scale)")
    ax.set_title(f"Algorithm comparison at {size:,} elements")
    ax.legend()
    ax.grid(True, axis="y", which="both", linestyle=":", alpha=0.5)

    path = os.path.join(CHARTS_DIR, f"bars_{size}.png")
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return path


def generate_all(records: List[Dict]) -> List[str]:
    os.makedirs(CHARTS_DIR, exist_ok=True)
    paths = line_chart_per_dataset(records)
    paths.append(bar_chart_largest_size(records))
    return paths


if __name__ == "__main__":
    recs = load_csv(CSV_PATH)
    out = generate_all(recs)
    print("Wrote charts:")
    for p in out:
        print(f"  {p}")
