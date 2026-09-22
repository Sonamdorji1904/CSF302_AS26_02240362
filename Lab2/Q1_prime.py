import math

# ------------------------------------------------------------
# 1. Naive Method: check divisibility from 2 to n-1
# ------------------------------------------------------------
def naive_prime_362(n_362):
    """
    Returns (is_prime, steps) using trial division up to n-1.
    Steps = number of modulo operations performed.
    """
    if n_362 < 2:
        return False, 0
    steps_362 = 0
    for i_362 in range(2, n_362):
        steps_362 += 1
        if n_362 % i_362 == 0:
            return False, steps_362
    return True, steps_362


# ------------------------------------------------------------
# 2. Optimized Method: check divisibility up to sqrt(n)
# ------------------------------------------------------------
def optimized_prime_362(n_362):
    """
    Returns (is_prime, steps) using trial division up to sqrt(n).
    Steps = number of modulo operations performed.
    """
    if n_362 < 2:
        return False, 0
    limit_362 = math.isqrt(n_362)          # integer square root
    steps_362 = 0
    for i_362 in range(2, limit_362 + 1):
        steps_362 += 1
        if n_362 % i_362 == 0:
            return False, steps_362
    return True, steps_362



# ------------------------------------------------------------
# 3. Input helper: get at least 10 integers
# ------------------------------------------------------------
def get_numbers_362():
    """
    Repeatedly ask the user for at least 10 integers.
    Returns a list of integers.
    """
    print("Please enter at least 10 integers (separated by spaces):")
    while True:
        raw_362 = input().strip().split()
        try:
            numbers_362 = [int(x_362) for x_362 in raw_362]
            if len(numbers_362) >= 10:
                return numbers_362
            else:
                print(f"Only {len(numbers_362)} numbers entered. Need at least 10. Try again:")
        except ValueError:
            print("Invalid input. Please enter only integers, separated by spaces.")


# ------------------------------------------------------------
# 4. Display results in a table
# ------------------------------------------------------------
def display_results_362(numbers_362, naive_results_362, opt_results_362):
    """
    Print a table comparing the two methods for each number.
    naive_results_362 and opt_results_362 are lists of (is_prime, steps).
    """
    print("\n" + "=" * 70)
    print(f"{'Number':>8}  {'Naive':^10}  {'Naive Steps':^12}  {'Optimized':^10}  {'Opt Steps':^12}")
    print("-" * 70)
    for idx_362, num_362 in enumerate(numbers_362):
        naive_bool_362, naive_steps_362 = naive_results_362[idx_362]
        opt_bool_362, opt_steps_362 = opt_results_362[idx_362]
        print(f"{num_362:>8}  {str(naive_bool_362):^10}  {naive_steps_362:^12}  {str(opt_bool_362):^10}  {opt_steps_362:^12}")
    print("=" * 70)


# ------------------------------------------------------------
# 5. Main program
# ------------------------------------------------------------
def main_362():
    # Get numbers
    numbers_362 = get_numbers_362()

    # Process each number with both methods
    naive_results_362 = []
    opt_results_362 = []
    for num_362 in numbers_362:
        naive_results_362.append(naive_prime_362(num_362))
        opt_results_362.append(optimized_prime_362(num_362))

    # Display results
    display_results_362(numbers_362, naive_results_362, opt_results_362)

    # Extra: Show time complexity note
    print("\n--- Complexity Summary ---")
    print("Naive method: O(n)        (up to n-1 divisions)")
    print("Optimized method: O(√n)   (up to √n divisions)")
    print("The optimized method is clearly faster for large n.")


# ------------------------------------------------------------
# Standard guard
# ------------------------------------------------------------
if __name__ == "__main__":
    main_362()
    
    