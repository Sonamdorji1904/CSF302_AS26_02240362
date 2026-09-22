import random

# Global counter for basic operations (multiplications and additions)
operations_362 = 0


# ---------------- Generate random matrix ----------------
def generate_matrix_362(n_362):
    """Return an n x n matrix with random integers (0–9)."""
    return [[random.randint(0, 9) for _ in range(n_362)] for _ in range(n_362)]


# ---------------- Display matrix ----------------
def display_matrix_362(matrix_362, label_362="Matrix"):
    """Pretty-print a matrix with an optional label."""
    print(f"\n{label_362}:")
    for row_362 in matrix_362:
        print("  ".join(f"{x:3}" for x in row_362))


# ---------------- Matrix multiplication (naive) with step counting ----------------
def multiply_matrices_362(A_362, B_362):
    """
    Multiply two n x n matrices (n must be a power of 2, but this works for any n).
    Counts every multiplication and addition as a basic operation.
    """
    global operations_362
    operations_362 = 0  # reset counter

    n_362 = len(A_362)
    # Initialize result matrix with zeros
    C_362 = [[0] * n_362 for _ in range(n_362)]

    for i_362 in range(n_362):
        for j_362 in range(n_362):
            sum_362 = 0
            for k_362 in range(n_362):
                # Multiplication
                mult_362 = A_362[i_362][k_362] * B_362[k_362][j_362]
                operations_362 += 1  # count the multiplication
                sum_362 += mult_362
                operations_362 += 1  # count the addition
            C_362[i_362][j_362] = sum_362

    return C_362


# ---------------- Input helper ----------------
def get_power_of_two_362():
    """Prompt user for a power-of-two dimension."""
    while True:
        try:
            n_362 = int(input("Enter matrix size (n, must be a power of 2, e.g., 2,4,8,...): "))
            if n_362 <= 0:
                print("Please enter a positive number.")
                continue
            # Check if it's a power of two
            if (n_362 & (n_362 - 1)) == 0:
                return n_362
            else:
                print("Not a power of two. Please enter 2, 4, 8, 16, ...")
        except ValueError:
            print("Invalid input. Please enter an integer.")


# ---------------- Main program ----------------
def main_362():
    print("=== SQUARE MATRIX MULTIPLICATION (n x n, n = power of 2) ===")

    n_362 = get_power_of_two_362()

    # Choose input method
    print("\nHow to fill matrices?")
    print("1. Random numbers (0–9)")
    print("2. Manual entry")
    choice_362 = input("Your choice (1/2): ")

    if choice_362 == '1':
        A_362 = generate_matrix_362(n_362)
        B_362 = generate_matrix_362(n_362)
        display_matrix_362(A_362, "Matrix A (random)")
        display_matrix_362(B_362, "Matrix B (random)")
    elif choice_362 == '2':
        print("\nEnter matrix A row by row, numbers separated by spaces:")
        A_362 = []
        for i_362 in range(n_362):
            while True:
                row_362 = input(f"Row {i_362+1}: ").strip().split()
                if len(row_362) != n_362:
                    print(f"Please enter exactly {n_362} numbers.")
                    continue
                try:
                    row_362 = [int(x) for x in row_362]
                    A_362.append(row_362)
                    break
                except ValueError:
                    print("Invalid number. Please enter integers only.")
        print("\nEnter matrix B row by row, numbers separated by spaces:")
        B_362 = []
        for i_362 in range(n_362):
            while True:
                row_362 = input(f"Row {i_362+1}: ").strip().split()
                if len(row_362) != n_362:
                    print(f"Please enter exactly {n_362} numbers.")
                    continue
                try:
                    row_362 = [int(x) for x in row_362]
                    B_362.append(row_362)
                    break
                except ValueError:
                    print("Invalid number. Please enter integers only.")
        display_matrix_362(A_362, "Matrix A (manual)")
        display_matrix_362(B_362, "Matrix B (manual)")
    else:
        print("Invalid choice. Exiting.")
        return

    # Multiply and display result
    C_362 = multiply_matrices_362(A_362, B_362)
    display_matrix_362(C_362, "Result Matrix C = A × B")

    print(f"\nNumber of basic operations (multiplications + additions): {operations_362}")
    print("(For n =", n_362, ", the expected count is 2 * n^3 =", 2 * n_362**3, ")")


# ---------------- Standard guard ----------------
if __name__ == "__main__":
    main_362()
