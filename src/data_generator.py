"""Generates the four kinds of test data the benchmark runs against.

The arrangement of the input matters as much as its size: an algorithm that
looks slow on random data can be the fastest choice on data that is already
mostly in order. These four generators let us probe that directly.

A fixed seed is used by default so that every run produces the same arrays.
That keeps comparisons between algorithms honest and makes results
reproducible.
"""

import random
from typing import List

DEFAULT_SEED = 506


def random_data(size: int, seed: int = DEFAULT_SEED) -> List[int]:
    """An unordered list of integers with no structure to exploit.

    This is the baseline case and where the quadratic sorts look worst.
    """
    rng = random.Random(seed)
    return [rng.randint(0, size * 10) for _ in range(size)]


def sorted_data(size: int, seed: int = DEFAULT_SEED) -> List[int]:
    """A list already in ascending order — the best case for adaptive sorts.

    Bubble sort and insertion sort should breeze through this; selection sort
    will not notice the difference.
    """
    return list(range(size))


def reverse_sorted_data(size: int, seed: int = DEFAULT_SEED) -> List[int]:
    """A list in descending order — the worst case for the quadratic sorts.

    Every element is out of place, so insertion and bubble sort do the maximum
    amount of shifting and swapping.
    """
    return list(range(size, 0, -1))


def partially_sorted_data(size: int, seed: int = DEFAULT_SEED) -> List[int]:
    """A mostly-ordered list with a small fraction of elements shuffled.

    This mimics real-world data that arrives roughly in order — think log
    entries or records appended over time with the occasional late insert.
    About 10% of positions are picked at random and swapped.
    """
    rng = random.Random(seed)
    arr = list(range(size))
    swaps = max(1, size // 10)
    for _ in range(swaps):
        a = rng.randint(0, size - 1)
        b = rng.randint(0, size - 1)
        arr[a], arr[b] = arr[b], arr[a]
    return arr


# Registry used by the benchmark so it can iterate over dataset types by name.
GENERATORS = {
    "Random": random_data,
    "Sorted": sorted_data,
    "Reverse Sorted": reverse_sorted_data,
    "Partially Sorted": partially_sorted_data,
}
