import random
import time

def linear_search_362(arr_362, target_362):
    for i_362 in range(len(arr_362)):
        if arr_362[i_362] == target_362:
            return i_362
    return -1

def binary_search_362(arr_362, target_362):
    low_362, high_362 = 0, len(arr_362) - 1
    while low_362 <= high_362:
        mid_362 = (low_362 + high_362) // 2
        if arr_362[mid_362] == target_362:
            return mid_362
        elif arr_362[mid_362] < target_362:
            low_362 = mid_362 + 1
        else:
            high_362 = mid_362 - 1
    return -1

def measure_search_362():
    sizes_362 = [1000, 5000, 10000, 50000, 100000, 500000, 1000000]
    repeats_362 = 5

    print("\nQuestion 1 – Linear vs Binary Search (avg time per search)")
    print("Size\t\tLinear (µs)\tBinary (µs)")
    print("-" * 50)

    for n_362 in sizes_362:
        total_lin_362, total_bin_362 = 0.0, 0.0

        for _ in range(repeats_362):
            arr_362 = [random.randint(0, 10 * n_362) for _ in range(n_362)]
            target_362 = random.choice(arr_362)

            start_362 = time.perf_counter()
            linear_search_362(arr_362, target_362)
            total_lin_362 += time.perf_counter() - start_362

            sorted_arr_362 = sorted(arr_362)
            start_362 = time.perf_counter()
            binary_search_362(sorted_arr_362, target_362)
            total_bin_362 += time.perf_counter() - start_362

        avg_lin_362 = (total_lin_362 / repeats_362) * 1e6
        avg_bin_362 = (total_bin_362 / repeats_362) * 1e6
        print(f"{n_362:>8}\t{avg_lin_362:>12.2f}\t{avg_bin_362:>12.2f}")

if __name__ == "__main__":
    measure_search_362()