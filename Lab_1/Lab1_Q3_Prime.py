import time
import math

def is_prime_naive_362(n_362):
    if n_362 < 2:
        return False
    for i_362 in range(2, n_362):
        if n_362 % i_362 == 0:
            return False
    return True

def is_prime_optimised_362(n_362):
    if n_362 < 2:
        return False
    limit_362 = int(math.isqrt(n_362))
    for i_362 in range(2, limit_362 + 1):
        if n_362 % i_362 == 0:
            return False
    return True

def sieve_eratosthenes_362(n_362):
    if n_362 < 2:
        return []
    is_prime_362 = [True] * (n_362 + 1)
    is_prime_362[0] = is_prime_362[1] = False
    for i_362 in range(2, int(math.isqrt(n_362)) + 1):
        if is_prime_362[i_362]:
            step_362 = i_362
            start_362 = i_362 * i_362
            is_prime_362[start_362:n_362+1:step_362] = [False] * ((n_362 - start_362)//step_362 + 1)
    return [i_362 for i_362, prime_362 in enumerate(is_prime_362) if prime_362]

def measure_primes_362():
    sizes_362 = [10000, 50000, 100000, 500000, 1000000]  
    repeats_362 = 1   # fewer repeats to save time

    print("\nQuestion 3 – Prime Generation (time to list all primes up to N)")
    print("N\t\tNaive (s)\tOptimised (s)\tSieve (s)")
    print("-" * 60)

    for n_362 in sizes_362:
        total_naive_362, total_opt_362, total_sieve_362 = 0.0, 0.0, 0.0

        for _ in range(repeats_362):
            # Naive (trial division all numbers)
            start_362 = time.perf_counter()
            [x_362 for x_362 in range(2, n_362+1) if is_prime_naive_362(x_362)]
            total_naive_362 += time.perf_counter() - start_362

            # Optimised (sqrt)
            start_362 = time.perf_counter()
            [x_362 for x_362 in range(2, n_362+1) if is_prime_optimised_362(x_362)]
            total_opt_362 += time.perf_counter() - start_362

            # Sieve
            start_362 = time.perf_counter()
            sieve_eratosthenes_362(n_362)
            total_sieve_362 += time.perf_counter() - start_362

        avg_naive_362 = total_naive_362 / repeats_362
        avg_opt_362   = total_opt_362 / repeats_362
        avg_sieve_362 = total_sieve_362 / repeats_362
        print(f"{n_362:>8}\t{avg_naive_362:>12.3f}\t{avg_opt_362:>12.3f}\t{avg_sieve_362:>12.3f}")

if __name__ == "__main__":
    measure_primes_362()