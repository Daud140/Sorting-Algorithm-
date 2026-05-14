"""
Empirical Analysis of Sorting Algorithms
Course: Analysis of Algorithms
Description: Implementation of Selection Sort, Bubble Sort, Quick Sort, and Merge Sort
             with time measurement, space analysis, and comparison/swap counting.
"""

import time
import sys

# ─────────────────────────────────────────────
# 1. SELECTION SORT
# ─────────────────────────────────────────────
def selection_sort(arr):
    """
    Selection Sort: Finds the minimum element repeatedly and places it at the front.
    Time Complexity: O(n^2) for all cases.
    Space Complexity: O(1) – in-place sorting, no extra memory needed.
    """
    arr = arr.copy()          # work on a copy so the original stays intact
    n = len(arr)
    comparisons = 0
    swaps = 0

    for i in range(n):
        min_idx = i           # assume current position holds minimum
        for j in range(i + 1, n):
            comparisons += 1
            if arr[j] < arr[min_idx]:
                min_idx = j   # found a new minimum

        if min_idx != i:      # swap only if a new minimum was found
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            swaps += 1

    return arr, comparisons, swaps


# ─────────────────────────────────────────────
# 2. BUBBLE SORT
# ─────────────────────────────────────────────
def bubble_sort(arr):
    """
    Bubble Sort: Repeatedly steps through the list, compares adjacent elements,
                 and swaps them if they are in the wrong order.
    Time Complexity: O(n^2) worst/average; O(n) best (already sorted, with optimization).
    Space Complexity: O(1) – in-place sorting.
    """
    arr = arr.copy()
    n = len(arr)
    comparisons = 0
    swaps = 0

    for i in range(n):
        swapped = False       # optimization: stop early if no swaps in a full pass
        for j in range(0, n - i - 1):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                swapped = True

        if not swapped:       # array is already sorted – no need to continue
            break

    return arr, comparisons, swaps


# ─────────────────────────────────────────────
# 3. QUICK SORT
# ─────────────────────────────────────────────
# Global counters (reset before each run)
qs_comparisons = 0
qs_swaps = 0

def _partition(arr, low, high):
    """
    Lomuto partition scheme: picks the last element as pivot,
    places it at its correct sorted position.
    """
    global qs_comparisons, qs_swaps
    pivot = arr[high]
    i = low - 1              # index of the smaller element

    for j in range(low, high):
        qs_comparisons += 1
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            qs_swaps += 1

    # Place pivot in its correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    qs_swaps += 1
    return i + 1

def _quick_sort_recursive(arr, low, high):
    """Recursive helper that sorts sub-arrays around the pivot."""
    if low < high:
        pi = _partition(arr, low, high)
        _quick_sort_recursive(arr, low, pi - 1)   # sort left of pivot
        _quick_sort_recursive(arr, pi + 1, high)  # sort right of pivot

def quick_sort(arr):
    """
    Quick Sort: Divides array around a pivot and recursively sorts sub-arrays.
    Time Complexity: O(n log n) average; O(n^2) worst (already sorted with last-element pivot).
    Space Complexity: O(log n) auxiliary – call stack space for recursion.
    """
    global qs_comparisons, qs_swaps
    qs_comparisons = 0
    qs_swaps = 0

    arr = arr.copy()
    sys.setrecursionlimit(10000)   # ensure deep recursion is allowed
    _quick_sort_recursive(arr, 0, len(arr) - 1)
    return arr, qs_comparisons, qs_swaps


# ─────────────────────────────────────────────
# 4. MERGE SORT
# ─────────────────────────────────────────────
ms_comparisons = 0

def _merge(arr, left, mid, right):
    """Merges two sorted halves: arr[left..mid] and arr[mid+1..right]."""
    global ms_comparisons
    left_part  = arr[left : mid + 1]    # copy left sub-array
    right_part = arr[mid + 1 : right + 1]  # copy right sub-array

    i = j = 0
    k = left  # pointer for the main array

    while i < len(left_part) and j < len(right_part):
        ms_comparisons += 1
        if left_part[i] <= right_part[j]:
            arr[k] = left_part[i]
            i += 1
        else:
            arr[k] = right_part[j]
            j += 1
        k += 1

    # Copy any remaining elements
    while i < len(left_part):
        arr[k] = left_part[i]
        i += 1; k += 1
    while j < len(right_part):
        arr[k] = right_part[j]
        j += 1; k += 1

def _merge_sort_recursive(arr, left, right):
    """Recursively divides the array into halves then merges them."""
    if left < right:
        mid = (left + right) // 2
        _merge_sort_recursive(arr, left, mid)
        _merge_sort_recursive(arr, mid + 1, right)
        _merge(arr, left, mid, right)

def merge_sort(arr):
    """
    Merge Sort: Divides array into halves, sorts each half, then merges.
    Time Complexity: O(n log n) for all cases – consistently efficient.
    Space Complexity: O(n) auxiliary – requires extra arrays during merging.
    """
    global ms_comparisons
    ms_comparisons = 0

    arr = arr.copy()
    _merge_sort_recursive(arr, 0, len(arr) - 1)
    return arr, ms_comparisons, 0   # merge sort swaps are not applicable


# ─────────────────────────────────────────────
# BENCHMARKING UTILITY
# ─────────────────────────────────────────────
def benchmark(sort_func, arr, runs=3):
    """
    Runs the given sorting function `runs` times and returns the average
    elapsed time along with comparisons and swaps from the last run.
    """
    times = []
    result, comparisons, swaps = None, 0, 0

    for _ in range(runs):
        start = time.perf_counter()          # high-resolution timer
        result, comparisons, swaps = sort_func(arr)
        end = time.perf_counter()
        times.append(end - start)

    avg_time = sum(times) / len(times)
    return avg_time, comparisons, swaps


# ─────────────────────────────────────────────
# MAIN: RUN ALL 16 EXPERIMENTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    # Define the four test arrays
    test_cases = {
        "Size 5  | Sorted"          : list(range(1, 6)),
        "Size 5  | Reverse Sorted"  : list(range(5, 0, -1)),
        "Size 100 | Sorted"         : list(range(1, 101)),
        "Size 100 | Reverse Sorted" : list(range(100, 0, -1)),
    }

    algorithms = {
        "Selection Sort": selection_sort,
        "Bubble Sort"   : bubble_sort,
        "Quick Sort"    : quick_sort,
        "Merge Sort"    : merge_sort,
    }

    print(f"\n{'='*90}")
    print(f"{'EMPIRICAL ANALYSIS OF SORTING ALGORITHMS':^90}")
    print(f"{'='*90}\n")

    results = {}   # store all results for PDF generation

    for algo_name, algo_func in algorithms.items():
        print(f"\n  [{algo_name}]")
        print(f"  {'-'*80}")
        print(f"  {'Test Case':<30} {'Avg Time (s)':>14} {'Comparisons':>14} {'Swaps':>10}")
        print(f"  {'-'*80}")
        results[algo_name] = {}

        for case_name, arr in test_cases.items():
            avg_time, comps, swaps = benchmark(algo_func, arr)
            results[algo_name][case_name] = {
                "time": avg_time,
                "comparisons": comps,
                "swaps": swaps,
            }
            print(f"  {case_name:<30} {avg_time:>14.8f} {comps:>14,} {swaps:>10,}")

    print(f"\n{'='*90}\n")
    print("Benchmark complete. Data ready for report generation.")
