"""
Q3: Binary Search vs Ternary Search (Menu-Driven Program)
==========================================================
- Binary Search:  T(n) = T(n/2) + O(1)  ->  O(log2 n)
- Ternary Search: T(n) = T(n/3) + O(1)  ->  O(log3 n)

Deliverables:
  1. Menu-driven source code
  2. Step/frequency count tables (best case, worst case, comparison)
  3. Analysis (at bottom as comment)
"""

import random

# ---------- GLOBAL ARRAY ----------
arr_362 = []

# ---------- BINARY SEARCH ----------
def binary_362(a_362, key_362):
    lo_362, hi_362 = 0, len(a_362) - 1
    comps_362 = 0
    while lo_362 <= hi_362:
        mid_362 = (lo_362 + hi_362) // 2
        comps_362 += 1
        if a_362[mid_362] == key_362:
            return mid_362, comps_362
        elif a_362[mid_362] < key_362:
            lo_362 = mid_362 + 1
        else:
            hi_362 = mid_362 - 1
    return -1, comps_362

# ---------- TERNARY SEARCH ----------
def ternary_362(a_362, key_362):
    lo_362, hi_362 = 0, len(a_362) - 1
    comps_362 = 0
    while lo_362 <= hi_362:
        third_362 = (hi_362 - lo_362) // 3
        m1_362 = lo_362 + third_362
        m2_362 = hi_362 - third_362
        comps_362 += 1
        if a_362[m1_362] == key_362:
            return m1_362, comps_362
        comps_362 += 1
        if a_362[m2_362] == key_362:
            return m2_362, comps_362
        comps_362 += 1
        if key_362 < a_362[m1_362]:
            hi_362 = m1_362 - 1
        elif key_362 > a_362[m2_362]:
            lo_362 = m2_362 + 1
        else:
            lo_362 = m1_362 + 1
            hi_362 = m2_362 - 1
    return -1, comps_362

# ---------- MENU FUNCTIONS ----------
def gen_array_362():
    global arr_362
    n_362 = int(input("Enter n (size of array): "))
    arr_362 = sorted(random.sample(range(1, n_362 * 10), n_362))
    print(f"Array of {n_362} sorted random numbers generated.")

def display_362():
    if not arr_362:
        print("Array is empty. Generate first (Option 1).")
        return
    print("Array:", arr_362)

def search_362(algo_362):
    if not arr_362:
        print("Array is empty. Generate first (Option 1).")
        return
    key_362 = int(input("Enter key to search: "))
    if algo_362 == "binary":
        idx_362, comps_362 = binary_362(arr_362, key_362)
        print(f"Binary Search: index = {idx_362}, comparisons = {comps_362}")
    else:
        idx_362, comps_362 = ternary_362(arr_362, key_362)
        print(f"Ternary Search: index = {idx_362}, comparisons = {comps_362}")

def best_case_362():
    """Best case: key is the middle element (binary) / first-third element (ternary)."""
    if not arr_362:
        print("Array is empty. Generate first (Option 1).")
        return
    n_362 = len(arr_362)
    bkey_362 = arr_362[n_362 // 2]
    tkey_362 = arr_362[n_362 // 3]
    _, bc_362 = binary_362(arr_362, bkey_362)
    _, tc_362 = ternary_362(arr_362, tkey_362)
    print(f"Best-case comparisons:")
    print(f"  Binary  (key = middle element {bkey_362}) : {bc_362}")
    print(f"  Ternary (key = first-third element {tkey_362}) : {tc_362}")

def worst_case_362():
    """Worst case: key is absent (always forces full traversal)."""
    if not arr_362:
        print("Array is empty. Generate first (Option 1).")
        return
    key_362 = -1  # definitely not in array (array has positive numbers)
    _, bc_362 = binary_362(arr_362, key_362)
    _, tc_362 = ternary_362(arr_362, key_362)
    print(f"Worst-case comparisons (key absent = {key_362}):")
    print(f"  Binary  : {bc_362}")
    print(f"  Ternary : {tc_362}")

def comparison_table_362():
    print(f"\n{'n':>8} | {'Binary comps':>13} | {'Ternary comps':>14}")
    print("-" * 42)
    for n_362 in [10, 100, 1000, 10000, 100000]:
        a_362 = sorted(random.sample(range(1, n_362 * 10), n_362))
        key_362 = -1  # worst case (absent)
        _, bc_362 = binary_362(a_362, key_362)
        _, tc_362 = ternary_362(a_362, key_362)
        print(f"{n_362:>8} | {bc_362:>13} | {tc_362:>14}")

# ---------- MENU ----------
def menu_362():
    while True:
        print("\n" + "=" * 50)
        print("  BINARY SEARCH vs TERNARY SEARCH (MENU)")
        print("=" * 50)
        print("1. Generate n sorted random numbers -> Array")
        print("2. Display Array")
        print("3. Search using Binary Search")
        print("4. Search using Ternary Search")
        print("5. Best-case step/frequency count")
        print("6. Worst-case step/frequency count")
        print("7. Comparison table across increasing n")
        print("8. Exit")

        choice_362 = input("Enter choice: ").strip()

        if choice_362 == "1":
            gen_array_362()
        elif choice_362 == "2":
            display_362()
        elif choice_362 == "3":
            search_362("binary")
        elif choice_362 == "4":
            search_362("ternary")
        elif choice_362 == "5":
            best_case_362()
        elif choice_362 == "6":
            worst_case_362()
        elif choice_362 == "7":
            comparison_table_362()
        elif choice_362 == "8":
            print("Exiting.")
            break
        else:
            print("Invalid choice. Try again.")

# ---------- MAIN ----------
if __name__ == "__main__":
    menu_362()

# ============================================================
# ANALYSIS / CONCLUSION
# ============================================================
# 1. Recurrences:
#       Binary  : T(n) = T(n/2) + O(1)   ->  O(log2 n)
#       Ternary : T(n) = T(n/3) + O(1)   ->  O(log3 n)
#
# 2. Theoretically, log3 n < log2 n. So a SINGLE ternary step
#    reduces the search space faster (by 1/3) than binary (1/2).
#    HOWEVER, each ternary step performs up to 2-3 comparisons
#    (checking both m1 and m2, then deciding the branch), while
#    binary performs only 1 comparison per step.
#
# 3. Effective comparison counts (observable in our table):
#       Binary  comparisons ~ log2(n)
#       Ternary comparisons ~ 3 * log3(n)  = 3 * log2(n)/log2(3)
#                           ~ 1.89 * log2(n)
#
#    So Ternary performs MORE comparisons in practice (~2x more)
#    than Binary, even though its depth is smaller.
#
# 4. Conclusion:
#    Binary Search is more efficient in terms of total comparisons
#    despite the smaller depth of Ternary Search. Theoretically both
#    are O(log n), but Binary Search has a smaller constant factor.
#    Hence, Binary Search is generally preferred over Ternary Search
#    for one-dimensional sorted arrays.
# ============================================================