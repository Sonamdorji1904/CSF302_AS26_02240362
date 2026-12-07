import time


# ---------- VALIDATION ----------
def validate_362(a_362, b_362, m_362):
    if m_362 < 1:
        raise ValueError("modulus m must be >= 1")
    if b_362 < 0:
        raise ValueError("exponent b must be >= 0")
    return a_362 % m_362          # negative base -> reduce mod m first


# ---------- NAIVE ----------
def naive_pow_362(a_362, b_362, m_362):
    a_362 = validate_362(a_362, b_362, m_362)
    result_362 = 1 % m_362        # zero exponent -> 1 mod m
    for _ in range(b_362):
        result_362 = (result_362 * a_362) % m_362
    return result_362


# ---------- BINARY (square-and-multiply, bitwise) ----------
def binary_pow_362(a_362, b_362, m_362):
    a_362 = validate_362(a_362, b_362, m_362)
    result_362 = 1 % m_362
    while b_362 > 0:
        if b_362 & 1:                         # odd exponent
            result_362 = (result_362 * a_362) % m_362
        a_362 = (a_362 * a_362) % m_362       # square
        b_362 >>= 1                           # halve exponent
    return result_362


# ---------- 1. COMPARE OUTPUTS ----------
print("=== Output Comparison ===")
print(f"{'a':>6} {'b':>6} {'m':>10} | {'Naive':>10} {'Binary':>10} {'pow()':>10} Match")
tests_362 = [(2, 10, 1000), (3, 200, 13), (7, 0, 5), (-5, 3, 7),
             (123, 456, 789), (10, 1000, 10**9 + 7), (5, 3, 1)]
for a_362, b_362, m_362 in tests_362:
    n_362 = naive_pow_362(a_362, b_362, m_362)
    bn_362 = binary_pow_362(a_362, b_362, m_362)
    p_362 = pow(a_362, b_362, m_362)
    print(f"{a_362:>6} {b_362:>6} {m_362:>10} | {n_362:>10} {bn_362:>10} {p_362:>10} {n_362 == bn_362 == p_362}")

# ---------- 2. INPUT VALIDATION ----------
print("\n=== Input Validation ===")
for a_362, b_362, m_362 in [(2, -3, 5), (2, 3, 0)]:
    try:
        binary_pow_362(a_362, b_362, m_362)
    except ValueError as e_362:
        print(f"binary_pow({a_362}, {b_362}, {m_362}) -> Error: {e_362}")
print(f"binary_pow(-5, 3, 7) -> {binary_pow_362(-5, 3, 7)}  (base reduced to {-5 % 7})")
print(f"binary_pow(9, 0, 4)  -> {binary_pow_362(9, 0, 4)}  (zero exponent)")

# ---------- 3. TIMING ----------
print("\n=== Execution Time (a=7, m=10^9+7) ===")
print(f"{'b':>10} | {'Naive (s)':>12} {'Binary (s)':>12} {'Speedup':>10}")
a_362, m_362 = 7, 10**9 + 7
for k_362 in range(1, 7):
    b_362 = 10 ** k_362
    t0_362 = time.perf_counter(); naive_pow_362(a_362, b_362, m_362); t1_362 = time.perf_counter()
    binary_pow_362(a_362, b_362, m_362); t2_362 = time.perf_counter()
    tn_362, tb_362 = t1_362 - t0_362, t2_362 - t1_362
    print(f"{b_362:>10} | {tn_362:>12.6f} {tb_362:>12.6f} {tn_362 / tb_362:>9.0f}x")
