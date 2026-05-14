# Sorting Algorithms Empirical Analysis

This repository contains a Python implementation and empirical analysis of four fundamental sorting algorithms:
1. Selection Sort
2. Bubble Sort
3. Quick Sort
4. Merge Sort

## Overview
The `sorting_algorithms.py` script implements these algorithms and includes a benchmarking utility to evaluate their performance across different test cases:
- Array of size 5 (Sorted)
- Array of size 5 (Reverse Sorted)
- Array of size 100 (Sorted)
- Array of size 100 (Reverse Sorted)

For each algorithm and test case, the script measures and outputs:
- **Average Execution Time** (in seconds)
- **Number of Comparisons**
- **Number of Swaps**

## Usage
To run the analysis, simply execute the script using Python:

```bash
python sorting_algorithms.py
```

This will execute the benchmark for all test combinations and print a formatted report in the console.

## Algorithm Details
- **Selection Sort:** O(n²) time complexity for all cases, O(1) space complexity. Finds the minimum element repeatedly and places it at the front.
- **Bubble Sort:** O(n²) worst/average time complexity, O(n) best case (already sorted). O(1) space complexity. Optimized to stop early if no swaps occur.
- **Quick Sort:** O(n log n) average time complexity. Uses Lomuto partition scheme and recursion.
- **Merge Sort:** O(n log n) time complexity for all cases, O(n) auxiliary space complexity. A stable, divide-and-conquer approach.
