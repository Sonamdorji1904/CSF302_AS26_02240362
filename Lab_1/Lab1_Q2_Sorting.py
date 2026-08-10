import random
import time

def bubble_sort_362(arr_362):
    n_362 = len(arr_362)
    for i_362 in range(n_362):
        swapped_362 = False
        for j_362 in range(0, n_362 - i_362 - 1):
            if arr_362[j_362] > arr_362[j_362 + 1]:
                arr_362[j_362], arr_362[j_362 + 1] = arr_362[j_362 + 1], arr_362[j_362]
                swapped_362 = True
        if not swapped_362:
            break

def merge_362(left_362, right_362):
    result_362 = []
    i_362 = j_362 = 0
    while i_362 < len(left_362) and j_362 < len(right_362):
        if left_362[i_362] <= right_362[j_362]:
            result_362.append(left_362[i_362])
            i_362 += 1
        else:
            result_362.append(right_362[j_362])
            j_362 += 1
    result_362.extend(left_362[i_362:])
    result_362.extend(right_362[j_362:])
    return result_362

def merge_sort_362(arr_362):
    if len(arr_362) <= 1:
        return arr_362
    mid_362 = len(arr_362) // 2
    left_362 = merge_sort_362(arr_362[:mid_362])
    right_362 = merge_sort_362(arr_362[mid_362:])
    return merge_362(left_362, right_362)

def measure_sorting_362():
    sizes_362 = [100, 500, 1000, 2000, 4000, 8000]
    repeats_362 = 3

    print("\nQuestion 2 – Bubble Sort vs Merge Sort (avg time)")
    print("Size\t\tBubble (ms)\tMerge (ms)")
    print("-" * 45)

    for n_362 in sizes_362:
        total_bub_362, total_mer_362 = 0.0, 0.0

        for _ in range(repeats_362):
            arr_362 = [random.randint(0, 10 * n_362) for _ in range(n_362)]

            arr_bub_362 = arr_362[:]
            start_362 = time.perf_counter()
            bubble_sort_362(arr_bub_362)
            total_bub_362 += time.perf_counter() - start_362

            arr_mer_362 = arr_362[:]
            start_362 = time.perf_counter()
            merge_sort_362(arr_mer_362)
            total_mer_362 += time.perf_counter() - start_362

        avg_bub_362 = (total_bub_362 / repeats_362) * 1000
        avg_mer_362 = (total_mer_362 / repeats_362) * 1000
        print(f"{n_362:>8}\t{avg_bub_362:>12.2f}\t{avg_mer_362:>12.2f}")

if __name__ == "__main__":
    measure_sorting_362()