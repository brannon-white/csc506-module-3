"""Run the whole pipeline: benchmark, then report, then charts.

Usage:
    python src/main.py            # run benchmark and regenerate everything
    python src/main.py --report   # skip the benchmark, rebuild report/charts
                                   # from the existing results/timings.csv

The --report flag is there because the benchmark takes several minutes (the
quadratic sorts at 50,000 elements are the bottleneck), while rebuilding the
tables and charts from cached timings is instant.
"""

import sys

from benchmark import CSV_PATH, load_csv, run_benchmark, write_csv
from charts import generate_all
from report import write_report


def main() -> None:
    rebuild_only = "--report" in sys.argv

    if rebuild_only:
        print("Loading cached timings...")
        records = load_csv(CSV_PATH)
    else:
        print("Running benchmark (this takes a few minutes)...\n")
        records = run_benchmark()
        write_csv(records)
        print(f"\nWrote {len(records)} timing records to {CSV_PATH}")

    write_report(records)
    print("Wrote results table to results/results_table.md")

    paths = generate_all(records)
    print(f"Wrote {len(paths)} charts to results/charts/")


if __name__ == "__main__":
    main()
