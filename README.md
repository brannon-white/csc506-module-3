# Sorting Algorithm Comparison Tool

A tool for measuring how four classic sorting algorithms behave on large
datasets. It implements bubble sort, selection sort, insertion sort, and merge
sort from scratch, runs them against several kinds of input at increasing
sizes, and reports which one wins in each situation.

The point isn't to build a faster sort than the one already in Python. It's to
show, with real measurements, why the choice of algorithm matters and how to
make that choice for a given kind of data.

## What's here

The `src` directory holds the working code:

- `sorting_algorithms.py` — the four sorts, each documented with its time and
  space behavior.
- `data_generator.py` — produces the four dataset types: random, already
  sorted, reverse sorted, and partially sorted.
- `benchmark.py` — times every algorithm against every dataset at every size
  and checks each result for correctness.
- `report.py` — turns the raw timings into a full table and a per-scenario
  "winner" table.
- `charts.py` — renders the timings as line and bar charts with matplotlib.
- `generate_essay.py` — builds the written analysis as a Word document, pulling
  its numbers from the benchmark so the prose stays accurate.
- `main.py` — runs the whole pipeline end to end.
- `test_sorting.py` — correctness tests for the four algorithms.

Outputs land in two places. The `results` directory gets the timing CSV, the
results tables, and the charts. The `analysis` directory gets the Word document.

## Requirements

Python 3.8 or newer, plus two libraries:

    pip install matplotlib python-docx

## Running it

Run the correctness tests first if you want to confirm the sorts work:

    python src/test_sorting.py

To run the full benchmark and regenerate the tables and charts:

    python src/main.py

This takes a few minutes. The bottleneck is the quadratic sorts at 50,000
elements, which is exactly the behavior the tool is meant to expose. The
results get written to `results/timings.csv`.

If you already have a `timings.csv` and just want to rebuild the report and
charts from it, skip the slow part:

    python src/main.py --report

To regenerate the Word document after a benchmark run:

    python src/generate_essay.py

## How the benchmark is kept fair

Two things matter for trustworthy numbers. First, each sort works on its own
copy of the input, so timing measures the sort and not the cost of building the
data, and every algorithm starts from an identical unsorted array. Second, the
data generators use a fixed random seed by default, so two runs produce the
same arrays and the comparison between algorithms is repeatable.

The smaller sizes are averaged over several trials to reduce noise. The
50,000-element runs happen once, because at that size the difference between the
algorithms is large enough that a single run already tells the story.

## What the results show

The full numbers and the written analysis live in `results/results_table.md`
and `analysis/Sorting_Algorithm_Analysis.docx`. The short version is that merge
sort is the right default for large or unpredictable data, insertion sort wins
on small or nearly-sorted input, and bubble and selection sort are better
understood as teaching tools than as production choices.
