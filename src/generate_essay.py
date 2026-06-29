"""Builds the written analysis as a Word document (.docx).

The prose is fixed, but the specific numbers it cites are pulled from the
benchmark CSV at build time so the essay can never drift out of sync with the
results. The charts produced by charts.py are embedded inline.

Run after the benchmark and charts exist:
    python src/generate_essay.py
"""

import os

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt

from benchmark import CSV_PATH, SIZES, load_csv
from data_generator import GENERATORS
from sorting_algorithms import ALGORITHMS

CHARTS_DIR = os.path.join(os.path.dirname(__file__), os.pardir, "results", "charts")
OUT_PATH = os.path.join(
    os.path.dirname(__file__), os.pardir, "analysis", "Sorting_Algorithm_Analysis.docx"
)


def _index(records):
    return {(r["algorithm"], r["dataset"], r["size"]): r["time_ms"] for r in records}


def _fmt(ms):
    if ms >= 1000:
        return f"{ms:,.0f} ms"
    if ms >= 10:
        return f"{ms:.1f} ms"
    return f"{ms:.2f} ms"


def _x_faster(slow, fast):
    return f"{slow / fast:,.0f}"


def add_heading(doc, text, level):
    doc.add_heading(text, level=level)


def add_body(doc, text):
    p = doc.add_paragraph(text)
    p.paragraph_format.space_after = Pt(8)
    return p


def build(records):
    idx = _index(records)
    big = SIZES[-1]

    # Pull the figures the prose leans on.
    merge_rand_big = idx[("Merge Sort", "Random", big)]
    bubble_rand_big = idx[("Bubble Sort", "Random", big)]
    selection_rand_big = idx[("Selection Sort", "Random", big)]
    insertion_rand_big = idx[("Insertion Sort", "Random", big)]
    insertion_sorted_big = idx[("Insertion Sort", "Sorted", big)]
    bubble_sorted_big = idx[("Bubble Sort", "Sorted", big)]
    selection_sorted_big = idx[("Selection Sort", "Sorted", big)]
    insertion_reverse_big = idx[("Insertion Sort", "Reverse Sorted", big)]

    doc = Document()

    # Document-wide default font.
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)

    title = doc.add_heading("Comparing Four Sorting Algorithms on Large Datasets", 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub = doc.add_paragraph("CSC 506 — Module 3")
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # --- Introduction ---
    add_heading(doc, "Overview", 1)
    add_body(
        doc,
        "Sorting is one of those problems that looks settled until you have to "
        "pick an algorithm for a specific job. The textbook answer is that "
        "merge sort and other n log n methods win and the quadratic sorts are "
        "obsolete, but that answer skips over the cases where a simpler sort is "
        "actually the right call. This project implements four sorts from "
        "scratch, runs them against four kinds of input at sizes from 1,000 up "
        "to 50,000 elements, and uses the measured times to work out when each "
        "one earns its place.",
    )
    add_body(
        doc,
        "The four algorithms are bubble sort, selection sort, insertion sort, "
        "and merge sort. The first three are comparison sorts with quadratic "
        "worst-case behavior; merge sort is the divide-and-conquer method that "
        "runs in n log n time. Every result below comes from the project's own "
        "benchmark rather than from theory alone.",
    )

    # --- How they work ---
    add_heading(doc, "How Each Algorithm Works", 1)
    add_body(
        doc,
        "Bubble sort walks the list over and over, swapping any two neighbors "
        "that are in the wrong order. Each pass pushes the next largest value "
        "to the end, so the sorted region grows from the back. The "
        "implementation here stops early if a full pass makes no swaps, which "
        "is what lets it handle already-sorted input quickly.",
    )
    add_body(
        doc,
        "Selection sort splits the list into a sorted front and an unsorted "
        "rest. On each pass it scans the entire unsorted part to find the "
        "smallest value and swaps it into the front. The scan happens no "
        "matter what the data looks like, so selection sort does roughly the "
        "same amount of work whether the input is random, sorted, or reversed.",
    )
    add_body(
        doc,
        "Insertion sort builds a sorted prefix one element at a time. It takes "
        "the next value and slides it left past any larger values until it "
        "lands in the right spot. When the data is already close to sorted "
        "there is almost nothing to slide, which is why insertion sort is the "
        "standout among the quadratic sorts on ordered data.",
    )
    add_body(
        doc,
        "Merge sort takes a different approach. It splits the list in half, "
        "sorts each half the same way, and then merges the two sorted halves "
        "back together in a single linear pass. The splitting gives it log n "
        "levels of recursion and each level costs a linear merge, which is "
        "where n log n comes from. The catch is memory: the merge step "
        "allocates new lists, so merge sort needs extra space proportional to "
        "the size of the input while the other three sort in place.",
    )

    # --- Method ---
    add_heading(doc, "How the Tests Were Run", 1)
    add_body(
        doc,
        "Each algorithm was timed against four dataset types: fully random, "
        "already sorted in ascending order, sorted in reverse, and partially "
        "sorted (an ordered list with about ten percent of its positions "
        "shuffled). Every combination was run at 1,000, 5,000, 10,000, and "
        "50,000 elements. The smaller sizes were averaged over several trials "
        "to smooth out noise; the 50,000-element runs were timed once because "
        "the gap between algorithms at that size is already wide enough to be "
        "unambiguous. Every timed run was checked against Python's built-in "
        "sorted() so that no incorrect result could slip into the numbers.",
    )

    # --- Results ---
    add_heading(doc, "Results", 1)
    add_body(
        doc,
        "The full timing table is below, with every value in milliseconds. The "
        "pattern is exactly what the theory predicts, but the size of the gap "
        "is worth seeing in real numbers. At 50,000 random elements merge sort "
        f"finished in {_fmt(merge_rand_big)}, while bubble sort took "
        f"{_fmt(bubble_rand_big)} — about {_x_faster(bubble_rand_big, merge_rand_big)} "
        "times longer for the same work.",
    )
    _add_results_table(doc, idx)

    add_body(doc, "")
    add_body(
        doc,
        "A few things stand out. Selection sort is almost indifferent to its "
        "input: it cost roughly the same on sorted, random, and reversed data "
        f"({_fmt(selection_sorted_big)}, {_fmt(selection_rand_big)}, and similar "
        "at 50,000) because it always scans the whole unsorted region. "
        "Insertion sort is the opposite — on already-sorted data at 50,000 it "
        f"finished in {_fmt(insertion_sorted_big)}, but on reverse-sorted data "
        f"it climbed to {_fmt(insertion_reverse_big)}, the difference between "
        "its best case and its worst case. Bubble sort's early-exit check gives "
        f"it the same trick on sorted data ({_fmt(bubble_sorted_big)}), though "
        "it is slower than insertion sort everywhere else.",
    )

    # --- Charts ---
    add_heading(doc, "Visualizing the Differences", 1)
    add_body(
        doc,
        "The charts below plot the same data. Both use a logarithmic time axis "
        "because merge sort is so much faster at scale that a linear axis would "
        "squash its line flat against the bottom and hide the trends in the "
        "other three.",
    )
    _add_image(doc, os.path.join(CHARTS_DIR, "bars_50000.png"),
               "Figure 1. All four algorithms at 50,000 elements across every "
               "dataset type.")
    _add_image(doc, os.path.join(CHARTS_DIR, "line_random.png"),
               "Figure 2. How each algorithm scales as random input grows. The "
               "quadratic sorts bend sharply upward while merge sort stays "
               "nearly flat.")
    _add_image(doc, os.path.join(CHARTS_DIR, "line_sorted.png"),
               "Figure 3. On already-sorted input, insertion and bubble sort "
               "collapse to a linear pass and actually beat merge sort.")

    # --- When to use each ---
    add_heading(doc, "When to Use Each Algorithm", 1)
    add_body(
        doc,
        "Merge sort is the default choice for anything large or unpredictable. "
        "Its n log n running time holds no matter how the data is arranged, so "
        "it never has a bad day the way the quadratic sorts do on reverse-"
        "sorted input. The price is the extra memory it needs for merging, "
        "which matters when the dataset is large enough that a second copy is a "
        "problem, or on hardware where memory is tight. If that constraint does "
        "not apply, merge sort is hard to argue against at scale.",
    )
    add_body(
        doc,
        "Insertion sort earns its keep on small or nearly-sorted data. The "
        "results show it beating merge sort outright when the input is already "
        "in order, and its low overhead makes it competitive on small arrays "
        "where merge sort's recursion and allocation are pure cost. This is not "
        "a fringe case: real systems sort small lists constantly, and many "
        "production sort routines (including the ones in standard libraries) "
        "fall back to insertion sort once a partition gets small enough. It is "
        "also a good fit for data that arrives mostly in order and only needs "
        "the occasional new element placed.",
    )
    add_body(
        doc,
        "Bubble sort is hard to recommend for real work. It does the same "
        "quadratic amount of swapping as insertion sort but with more overhead, "
        "so insertion sort beats it in nearly every case measured here. Its one "
        "genuine virtue is that it is the easiest of the four to explain and "
        "implement correctly, which is why it survives as a teaching tool. If "
        "the goal is to actually sort data rather than to learn how sorting "
        "works, reach for insertion sort instead.",
    )
    add_body(
        doc,
        "Selection sort has one narrow advantage: it makes the fewest swaps of "
        "any of these, at most one per pass. If writes are far more expensive "
        "than reads — for instance sorting records in a medium where each write "
        "has a real cost — that property can matter. For ordinary in-memory "
        "sorting it is dominated by insertion sort, which adapts to friendly "
        "data while selection sort never does.",
    )

    # --- Recommendation summary ---
    add_heading(doc, "Recommendations at a Glance", 1)
    add_body(
        doc,
        "The short version: use merge sort (or another n log n sort) for large "
        "or arbitrary data; use insertion sort for small inputs and for data "
        "that is already close to sorted; treat bubble sort and selection sort "
        "as learning tools rather than production choices, with selection sort "
        "reserved for the rare case where minimizing writes is the priority. "
        "The single most important factor in the decision is the size of the "
        "input, and the second is how ordered it already is. Both of those are "
        "usually known ahead of time, which is what makes choosing the right "
        "sort a practical decision rather than a guess.",
    )

    return doc


def _add_results_table(doc, idx):
    headers = ["Dataset", "Algorithm"] + [f"{s:,}" for s in SIZES]
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Light Grid Accent 1"
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = h
        hdr[i].paragraphs[0].runs[0].bold = True

    for dataset in GENERATORS:
        for algo in ALGORITHMS:
            row = table.add_row().cells
            row[0].text = dataset
            row[1].text = algo
            for k, s in enumerate(SIZES):
                row[2 + k].text = _fmt(idx[(algo, dataset, s)]).replace(" ms", "")

    note = doc.add_paragraph(
        "Table 1. Execution time in milliseconds for every algorithm, dataset "
        "type, and size."
    )
    note.runs[0].italic = True
    note.runs[0].font.size = Pt(9)


def _add_image(doc, path, caption):
    if not os.path.exists(path):
        add_body(doc, f"[chart missing: {path}]")
        return
    doc.add_picture(path, width=Inches(6.0))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap = doc.add_paragraph(caption)
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.runs[0].italic = True
    cap.runs[0].font.size = Pt(9)


def main():
    records = load_csv(CSV_PATH)
    doc = build(records)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    doc.save(OUT_PATH)
    print(f"Wrote essay to {OUT_PATH}")


if __name__ == "__main__":
    main()
