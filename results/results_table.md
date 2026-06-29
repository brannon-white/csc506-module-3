# Performance Results

## Full Timing Table

| Dataset | Algorithm | 1,000 elements | 5,000 elements | 10,000 elements | 50,000 elements |
| --- | --- | --- | --- | --- | --- |
| Random | Bubble Sort | 41.5 | 1,063 | 4,377 | 109,780 |
| Random | Selection Sort | 16.8 | 425.3 | 1,709 | 42,533 |
| Random | Insertion Sort | 20.7 | 513.2 | 2,143 | 54,772 |
| Random | Merge Sort | 1.807 | 10.3 | 22.8 | 130.7 |
| Sorted | Bubble Sort | 0.046 | 0.249 | 0.494 | 2.481 |
| Sorted | Selection Sort | 16.6 | 428.0 | 1,708 | 42,462 |
| Sorted | Insertion Sort | 0.090 | 0.468 | 0.953 | 4.748 |
| Sorted | Merge Sort | 1.174 | 6.874 | 14.5 | 81.0 |
| Reverse Sorted | Bubble Sort | 55.1 | 1,494 | 6,066 | 153,648 |
| Reverse Sorted | Selection Sort | 18.1 | 462.6 | 1,863 | 46,283 |
| Reverse Sorted | Insertion Sort | 38.8 | 1,032 | 4,222 | 104,209 |
| Reverse Sorted | Merge Sort | 1.226 | 7.285 | 15.4 | 85.1 |
| Partially Sorted | Bubble Sort | 25.5 | 700.0 | 2,846 | 71,825 |
| Partially Sorted | Selection Sort | 16.7 | 426.5 | 1,708 | 44,324 |
| Partially Sorted | Insertion Sort | 4.505 | 114.2 | 466.5 | 13,010 |
| Partially Sorted | Merge Sort | 1.593 | 9.942 | 21.3 | 124.6 |

All times are milliseconds, averaged over multiple trials at the smaller sizes and a single trial at 50,000 elements.

## Fastest Algorithm Per Scenario

| Dataset | 1,000 | 5,000 | 10,000 | 50,000 |
| --- | --- | --- | --- | --- |
| Random | Merge Sort (1.807 ms) | Merge Sort (10.3 ms) | Merge Sort (22.8 ms) | Merge Sort (130.7 ms) |
| Sorted | Bubble Sort (0.046 ms) | Bubble Sort (0.249 ms) | Bubble Sort (0.494 ms) | Bubble Sort (2.481 ms) |
| Reverse Sorted | Merge Sort (1.226 ms) | Merge Sort (7.285 ms) | Merge Sort (15.4 ms) | Merge Sort (85.1 ms) |
| Partially Sorted | Merge Sort (1.593 ms) | Merge Sort (9.942 ms) | Merge Sort (21.3 ms) | Merge Sort (124.6 ms) |
