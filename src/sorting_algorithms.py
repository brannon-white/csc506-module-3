"""Four classic comparison sorts, implemented from scratch.

Each function takes a list and returns a new sorted list, leaving the caller's
original list untouched. Working on a copy keeps the benchmark fair: every
algorithm starts from an identical, unsorted array on every trial.

The implementations favor clarity over micro-optimization. The point of this
module is to show how each algorithm behaves, not to beat Python's built-in
Timsort (which it never will).
"""

from typing import List


def bubble_sort(data: List[int]) -> List[int]:
    """Repeatedly walk the list, swapping adjacent out-of-order pairs.

    After each full pass the largest remaining element has "bubbled" to its
    final spot, so the unsorted region shrinks by one each time. The early-exit
    flag turns an already-sorted input into a single O(n) pass.

    Time: O(n^2) worst and average, O(n) best (already sorted).
    Space: O(1) beyond the working copy.
    """
    arr = list(data)
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def selection_sort(data: List[int]) -> List[int]:
    """Find the smallest remaining element and place it at the front.

    The list is split into a growing sorted prefix and an unsorted remainder.
    Each pass scans the remainder for its minimum and swaps it into place.
    There is no early exit: the scan always happens, which is why selection
    sort is insensitive to how the data is arranged going in.

    Time: O(n^2) in every case.
    Space: O(1) beyond the working copy.
    """
    arr = list(data)
    n = len(arr)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr


def insertion_sort(data: List[int]) -> List[int]:
    """Grow a sorted prefix by inserting each new element where it belongs.

    Take the next element and shift larger elements in the sorted prefix one
    slot to the right until there's a gap for it. When the data is already
    nearly sorted, the inner shift loop barely runs, which makes this the
    fastest of the three quadratic sorts on ordered or partially ordered input.

    Time: O(n^2) worst and average, O(n) best (already sorted).
    Space: O(1) beyond the working copy.
    """
    arr = list(data)
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(data: List[int]) -> List[int]:
    """Split the list in half, sort each half, then merge them in order.

    This is the divide-and-conquer sort. The recursion halves the problem on
    each level (log n levels) and merging a level costs a linear pass, giving
    n log n total. It pays that speed back in memory: each merge allocates a
    new list, so it needs O(n) extra space rather than sorting in place.

    Time: O(n log n) in every case.
    Space: O(n) for the merge buffers.
    """
    arr = list(data)
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)


def _merge(left: List[int], right: List[int]) -> List[int]:
    """Merge two already-sorted lists into one sorted list."""
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    # One side is exhausted; the other is already sorted, so tack it on.
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


# Registry used by the benchmark so it can iterate over algorithms by name.
ALGORITHMS = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
}
