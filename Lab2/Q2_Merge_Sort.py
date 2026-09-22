import random

# Global variable to count comparisons during sorting
comparisons_362 = 0


# ---------------- Merge Sort (Ascending) ----------------
def merge_362(arr_362, left_362, mid_362, right_362):
    global comparisons_362

    left_part_362 = arr_362[left_362:mid_362 + 1]
    right_part_362 = arr_362[mid_362 + 1:right_362 + 1]

    i_362 = 0
    j_362 = 0
    k_362 = left_362

    while i_362 < len(left_part_362) and j_362 < len(right_part_362):
        comparisons_362 += 1
        if left_part_362[i_362] <= right_part_362[j_362]:
            arr_362[k_362] = left_part_362[i_362]
            i_362 += 1
        else:
            arr_362[k_362] = right_part_362[j_362]
            j_362 += 1
        k_362 += 1

    while i_362 < len(left_part_362):
        arr_362[k_362] = left_part_362[i_362]
        i_362 += 1
        k_362 += 1

    while j_362 < len(right_part_362):
        arr_362[k_362] = right_part_362[j_362]
        j_362 += 1
        k_362 += 1


def merge_sort_362(arr_362, left_362, right_362):
    if left_362 >= right_362:
        return

    mid_362 = (left_362 + right_362) // 2
    merge_sort_362(arr_362, left_362, mid_362)
    merge_sort_362(arr_362, mid_362 + 1, right_362)
    merge_362(arr_362, left_362, mid_362, right_362)


def sort_ascending_362(arr_362):
    global comparisons_362
    comparisons_362 = 0
    merge_sort_362(arr_362, 0, len(arr_362) - 1)
    return comparisons_362


# ---------------- Selection Sort (Descending) ----------------
def sort_descending_362(arr_362):
    global comparisons_362
    comparisons_362 = 0
    n_362 = len(arr_362)

    for i_362 in range(n_362):
        max_idx_362 = i_362
        for j_362 in range(i_362 + 1, n_362):
            comparisons_362 += 1
            if arr_362[j_362] > arr_362[max_idx_362]:
                max_idx_362 = j_362

        arr_362[i_362], arr_362[max_idx_362] = arr_362[max_idx_362], arr_362[i_362]

    return comparisons_362


# ---------------- Utility functions ----------------
def generate_random_362(n_362):
    return [random.randint(1, 1000) for _ in range(n_362)]


def display_362(arr_362):
    print("Array:", arr_362)


def get_positive_number_362():
    while True:
        try:
            value_362 = int(input("Enter number of elements: "))
            if value_362 > 0:
                return value_362
            print("Please enter a positive number.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def build_test_case_362(n_362, mode_362):
    if mode_362 == "random":
        return generate_random_362(n_362)
    if mode_362 == "sorted":
        return list(range(1, n_362 + 1))
    if mode_362 == "descending":
        return list(range(n_362, 0, -1))
    raise ValueError("Unknown mode")


def print_result_362(label_362, arr_362, steps_362):
    print(f"{label_362}: {arr_362}")
    print(f"Number of comparisons (steps): {steps_362}")


# ---------------- Menu ----------------
def main_362():
    arr_362 = []
    n_362 = 0

    while True:
        print("\n" + "=" * 50)
        print("MERGE SORT ANALYSIS")
        print("1. Generate n random numbers → Array")
        print("2. Display Array")
        print("3. Sort in Ascending Order using Merge Sort")
        print("4. Sort in Descending Order using Selection Sort")
        print("5. Time Complexity for ascending random data")
        print("6. Time Complexity for ascending already sorted data")
        print("7. Time Complexity for ascending descending-sorted data")
        print("8. Exit")

        choice_362 = input("Enter your choice: ")

        if choice_362 == '1':
            n_362 = get_positive_number_362()
            arr_362 = generate_random_362(n_362)
            print(f"Generated {n_362} random numbers.")

        elif choice_362 == '2':
            display_362(arr_362)

        elif choice_362 == '3':
            if not arr_362:
                print("Array is empty. Generate numbers first (Option 1).")
            else:
                arr_copy_362 = arr_362[:]
                steps_362 = sort_ascending_362(arr_copy_362)
                print_result_362("Sorted (Ascending)", arr_copy_362, steps_362)

        elif choice_362 == '4':
            if not arr_362:
                print("Array is empty. Generate numbers first (Option 1).")
            else:
                arr_copy_362 = arr_362[:]
                steps_362 = sort_descending_362(arr_copy_362)
                print_result_362("Sorted (Descending)", arr_copy_362, steps_362)

        elif choice_362 in {'5', '6', '7'}:
            modes_362 = {
                '5': "random",
                '6': "sorted",
                '7': "descending"
            }

            if n_362 == 0:
                n_362 = get_positive_number_362()

            test_arr_362 = build_test_case_362(n_362, modes_362[choice_362])
            steps_362 = sort_ascending_362(test_arr_362)

            print(f"{modes_362[choice_362].capitalize()} data sorted (ascending).")
            print(f"Comparisons: {steps_362}")

        elif choice_362 == '8':
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main_362()
    

