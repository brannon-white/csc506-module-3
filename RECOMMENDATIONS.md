# Choosing a Sorting Algorithm

A practical guide to picking among the four algorithms in this project. The
decision comes down to two questions you can almost always answer before you
start: how big is the data, and how ordered is it already?

## Start with the size

For anything large, use merge sort. Its n log n running time means it scales
smoothly, and unlike the quadratic sorts it has no catastrophic worst case that
a particular input can trigger. The one thing to watch is memory: merge sort
needs room for a second copy of the data during merging. If that extra space is
a problem, you want a different n log n sort that works in place, but among the
four here merge sort is the only one that scales.

For small inputs, the picture flips. Merge sort's recursion and allocation are
overhead that a simple sort avoids, so insertion sort is often faster on short
arrays. This is why real-world sort implementations frequently switch to
insertion sort once a sub-list gets small enough.

## Then look at how ordered the data is

If the data is already sorted or nearly sorted, insertion sort is the best
choice regardless of size. It does almost no work when elements are already in
place, and in the benchmark it beats merge sort outright on ordered input.
Bubble sort gets the same speedup on fully sorted data thanks to its early-exit
check, but it is slower than insertion sort the moment any disorder appears.

If the data is random or reverse sorted, the quadratic sorts hit their worst
behavior and merge sort pulls far ahead. Reverse-sorted input is the worst case
for insertion and bubble sort, so this is where the n log n advantage is largest.

## Quick reference

| Situation | Best choice | Why |
| --- | --- | --- |
| Large, random or unknown order | Merge sort | n log n scaling, no bad-case blowup |
| Large, but already nearly sorted | Insertion sort | Adapts to order; close to a single linear pass |
| Small (roughly a few dozen elements or fewer) | Insertion sort | Low overhead beats merge sort's recursion |
| Writes are far more expensive than reads | Selection sort | Makes the fewest swaps, one per pass |
| Learning or teaching sorting | Bubble sort | Simplest to explain and implement correctly |

## What to avoid

Don't use bubble sort for real work. It does the same amount of swapping as
insertion sort but with more overhead, so insertion sort beats it in nearly
every case. Its value is as a teaching example, not a tool.

Don't reach for any of the quadratic sorts on large random data. The gap is not
small. At 50,000 elements the quadratic sorts run hundreds of times slower than
merge sort, and that gap only widens as the data grows.
