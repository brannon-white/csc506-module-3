"""Correctness checks for the four sorting algorithms.

Run with: python src/test_sorting.py

These confirm each algorithm matches Python's built-in sorted() across the
cases that tend to expose bugs: empty lists, single elements, duplicates,
negative numbers, already-sorted and reverse-sorted input, and a batch of
random arrays. The benchmark also checks correctness on every timed run, but
these tests stand on their own and run in well under a second.
"""

import random

from data_generator import GENERATORS
from sorting_algorithms import ALGORITHMS

EDGE_CASES = [
    [],
    [1],
    [2, 1],
    [3, 3, 3],
    [5, -2, 9, -2, 0, 5, -100, 42],
    list(range(20)),
    list(range(20, 0, -1)),
]


def main() -> None:
    failures = 0
    checks = 0

    for name, sort_func in ALGORITHMS.items():
        # Edge cases.
        for case in EDGE_CASES:
            checks += 1
            if sort_func(case) != sorted(case):
                failures += 1
                print(f"FAIL: {name} on {case}")

        # Random arrays.
        rng = random.Random(0)
        for _ in range(50):
            arr = [rng.randint(-1000, 1000) for _ in range(rng.randint(0, 200))]
            checks += 1
            if sort_func(arr) != sorted(arr):
                failures += 1
                print(f"FAIL: {name} on random array of length {len(arr)}")

        # Each generated dataset type at a modest size.
        for gen in GENERATORS.values():
            arr = gen(500)
            checks += 1
            if sort_func(arr) != sorted(arr):
                failures += 1
                print(f"FAIL: {name} on {gen.__name__}")

        # The sort must not mutate the caller's list.
        original = [4, 2, 7, 1]
        snapshot = list(original)
        sort_func(original)
        checks += 1
        if original != snapshot:
            failures += 1
            print(f"FAIL: {name} mutated its input")

    print(f"\nRan {checks} checks across {len(ALGORITHMS)} algorithms.")
    if failures:
        print(f"{failures} FAILED")
        raise SystemExit(1)
    print("All passed.")


if __name__ == "__main__":
    main()
