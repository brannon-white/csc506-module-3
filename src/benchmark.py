"""Times every algorithm against every dataset type at every size.

The benchmark copies the input inside each sort (see sorting_algorithms), so
the timing here measures the sort itself and not the cost of building the data.
Small sizes are averaged over several trials to smooth out noise; the largest
size runs once because the quadratic sorts are slow enough that a single run is
already a clear signal and repeating it would add minutes for no real gain.

Correctness is checked on every single run: the result is compared against
Python's built-in sorted(). A wrong sort never makes it into the timing table.
"""

import csv
import os
import time
from typing import Dict, List

from data_generator import GENERATORS
from sorting_algorithms import ALGORITHMS

SIZES = [1000, 5000, 10000, 50000]

# More trials at small sizes (cheap, noisier) and a single trial at the top
# size (expensive, already a clear signal).
TRIALS_BY_SIZE = {1000: 5, 5000: 3, 10000: 3, 50000: 1}

RESULTS_DIR = os.path.join(os.path.dirname(__file__), os.pardir, "results")
CSV_PATH = os.path.join(RESULTS_DIR, "timings.csv")


def _time_one(sort_func, data: List[int]) -> float:
    """Run a sort once and return elapsed seconds, raising if the result is wrong."""
    start = time.perf_counter()
    result = sort_func(data)
    elapsed = time.perf_counter() - start
    if result != sorted(data):
        raise AssertionError("sort produced an incorrectly ordered result")
    return elapsed


def run_benchmark(verbose: bool = True) -> List[Dict]:
    """Run the full matrix and return a list of result records.

    Each record is a dict with the algorithm name, dataset type, size, and the
    average time in milliseconds.
    """
    records: List[Dict] = []
    for size in SIZES:
        trials = TRIALS_BY_SIZE[size]
        for dataset_name, generator in GENERATORS.items():
            data = generator(size)
            for algo_name, sort_func in ALGORITHMS.items():
                times = [_time_one(sort_func, data) for _ in range(trials)]
                avg_ms = (sum(times) / len(times)) * 1000
                records.append(
                    {
                        "algorithm": algo_name,
                        "dataset": dataset_name,
                        "size": size,
                        "time_ms": round(avg_ms, 3),
                    }
                )
                if verbose:
                    print(
                        f"{algo_name:<15} {dataset_name:<17} "
                        f"n={size:<6} {avg_ms:>12.3f} ms"
                    )
    return records


def write_csv(records: List[Dict], path: str = CSV_PATH) -> None:
    """Persist the raw timing records to CSV for the report and charts."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["algorithm", "dataset", "size", "time_ms"]
        )
        writer.writeheader()
        writer.writerows(records)


def load_csv(path: str = CSV_PATH) -> List[Dict]:
    """Read timing records back from CSV, restoring numeric types."""
    with open(path, newline="") as f:
        records = list(csv.DictReader(f))
    for r in records:
        r["size"] = int(r["size"])
        r["time_ms"] = float(r["time_ms"])
    return records


if __name__ == "__main__":
    recs = run_benchmark()
    write_csv(recs)
    print(f"\nWrote {len(recs)} records to {CSV_PATH}")
