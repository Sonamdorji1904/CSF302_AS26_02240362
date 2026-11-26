"""In-place quicksorts. No sorted() or list.sort() is used here.

Implementation names end in _362. Public compatibility names at the
bottom match the assignment, including the cutoff keyword.
Both sorts modify the input list and return None.
"""

import random as random_362


def partition_362(a_362, low_362, high_362):
    """Lomuto partition with the last element as pivot."""
    pivot_362 = a_362[high_362]
    i_362 = low_362
    for j_362 in range(low_362, high_362):
        if a_362[j_362] <= pivot_362:
            a_362[i_362], a_362[j_362] = a_362[j_362], a_362[i_362]
            i_362 += 1
    a_362[i_362], a_362[high_362] = a_362[high_362], a_362[i_362]
    return i_362


def basic_sort_362(a_362, low_362, high_362):
    if low_362 < high_362:
        pivot_index_362 = partition_362(a_362, low_362, high_362)
        basic_sort_362(a_362, low_362, pivot_index_362 - 1)
        basic_sort_362(a_362, pivot_index_362 + 1, high_362)


def quicksort_basic_362(a_362):
    """Textbook recursive quicksort; bad inputs can cause RecursionError."""
    basic_sort_362(a_362, 0, len(a_362) - 1)


def insertion_sort_362(a_362, low_362, high_362):
    """Insertion sort on the inclusive interval low..high."""
    for i_362 in range(low_362 + 1, high_362 + 1):
        value_362 = a_362[i_362]
        j_362 = i_362 - 1
        while j_362 >= low_362 and a_362[j_362] > value_362:
            a_362[j_362 + 1] = a_362[j_362]
            j_362 -= 1
        a_362[j_362 + 1] = value_362


def improved_sort_362(a_362, low_362, high_362, cutoff_362):
    while low_362 < high_362:
        if high_362 - low_362 + 1 <= cutoff_362:
            insertion_sort_362(a_362, low_362, high_362)
            return

        pivot_362 = a_362[random_362.randint(low_362, high_362)]
        left_362 = low_362
        scan_362 = low_362
        right_362 = high_362

        # Three groups: less than pivot, equal to pivot, greater than pivot.
        while scan_362 <= right_362:
            if a_362[scan_362] < pivot_362:
                a_362[left_362], a_362[scan_362] = a_362[scan_362], a_362[left_362]
                left_362 += 1
                scan_362 += 1
            elif a_362[scan_362] > pivot_362:
                a_362[scan_362], a_362[right_362] = a_362[right_362], a_362[scan_362]
                right_362 -= 1
                # Check the swapped-in value before advancing scan.
            else:
                scan_362 += 1

        # The equal group left..right is already finished.
        # Recurse on the smaller side and loop on the larger side.
        if left_362 - low_362 < high_362 - right_362:
            improved_sort_362(a_362, low_362, left_362 - 1, cutoff_362)
            low_362 = right_362 + 1
        else:
            improved_sort_362(a_362, right_362 + 1, high_362, cutoff_362)
            high_362 = left_362 - 1


def quicksort_improved_362(a_362, cutoff_362=16):
    """Random pivot, three-way partition, insertion cutoff, bounded stack."""
    if not isinstance(cutoff_362, int) or cutoff_362 < 1:
        raise ValueError("cutoff must be a positive integer.")
    improved_sort_362(a_362, 0, len(a_362) - 1, cutoff_362)


# Public API required by the assignment.
quicksort_basic = quicksort_basic_362


def quicksort_improved(a_362, cutoff=16):
    """Keep the assignment's cutoff keyword; implementation uses _362."""
    quicksort_improved_362(a_362, cutoff)


if __name__ == "__main__":
    a_362 = [500, 100, 500, -20, 100, 0]
    quicksort_improved_362(a_362)
    print(a_362)
