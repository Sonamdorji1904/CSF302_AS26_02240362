import time, random


# ---------- MATRIX MULTIPLY (mod m) ----------
def mat_mult_362(A_362, B_362, m_362):
    d_362 = len(A_362)
    C_362 = [[0] * d_362 for _ in range(d_362)]
    for i_362 in range(d_362):
        for k_362 in range(d_362):
            a_362 = A_362[i_362][k_362]
            if a_362 == 0:
                continue
            for j_362 in range(d_362):
                C_362[i_362][j_362] += a_362 * B_362[k_362][j_362]
        for j_362 in range(d_362):
            C_362[i_362][j_362] %= m_362
    return C_362


# ---------- IDENTITY ----------
def identity_362(d_362):
    return [[1 if i_362 == j_362 else 0 for j_362 in range(d_362)] for i_362 in range(d_362)]


# ---------- NAIVE ----------
def naive_mat_pow_362(A_362, n_362, m_362):
    R_362 = [[x % m_362 for x in row] for row in identity_362(len(A_362))]
    for _ in range(n_362):
        R_362 = mat_mult_362(R_362, A_362, m_362)
    return R_362


# ---------- BINARY (repeated squaring) ----------
def binary_mat_pow_362(A_362, n_362, m_362):
    R_362 = [[x % m_362 for x in row] for row in identity_362(len(A_362))]
    A_362 = [[x % m_362 for x in row] for row in A_362]
    while n_362 > 0:
        if n_362 & 1:
            R_362 = mat_mult_362(R_362, A_362, m_362)
        A_362 = mat_mult_362(A_362, A_362, m_362)
        n_362 >>= 1
    return R_362


# ---------- FIBONACCI ----------
def fib_362(n_362, m_362):
    # [[1,1],[1,0]]^n = [[F(n+1), F(n)], [F(n), F(n-1)]]
    return binary_mat_pow_362([[1, 1], [1, 0]], n_362, m_362)[0][1]


# ---------- WALKS IN GRAPH ----------
def count_walks_362(adj_362, u_362, v_362, k_362, m_362):
    return binary_mat_pow_362(adj_362, k_362, m_362)[u_362][v_362]


MOD_362 = 10**9 + 7

# 1. Compare naive vs binary
print("=== Naive vs Binary Comparison ===")
tests_362 = [([[1, 1], [1, 0]], 10, 1000),
             ([[2, 3], [4, 5]], 7, 97),
             ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 5, 1000),
             ([[3, 0], [0, 3]], 0, 10)]
for A_362, n_362, m_362 in tests_362:
    nv_362 = naive_mat_pow_362(A_362, n_362, m_362)
    bn_362 = binary_mat_pow_362(A_362, n_362, m_362)
    print(f"A={A_362}, n={n_362}, m={m_362}")
    print(f"  Naive : {nv_362}\n  Binary: {bn_362}\n  Match : {nv_362 == bn_362}")

# 2. Fibonacci
print("\n=== Fibonacci mod m ===")
for n_362 in [10, 20, 50, 100]:
    print(f"F({n_362}) mod {MOD_362} = {fib_362(n_362, MOD_362)}")
t0_362 = time.perf_counter()
big_362 = fib_362(10**18, MOD_362)
print(f"F(10^18) mod (10^9+7) = {big_362}  ({time.perf_counter() - t0_362:.6f}s)")

# 3. Walks in directed graph: 0->1, 0->2, 1->2, 2->0, 2->3, 3->0
print("\n=== Walks of exactly k edges ===")
adj_362 = [[0, 1, 1, 0],
           [0, 0, 1, 0],
           [1, 0, 0, 1],
           [1, 0, 0, 0]]
print("Edges: 0->1, 0->2, 1->2, 2->0, 2->3, 3->0")
for k_362 in [1, 2, 3, 5, 10, 100]:
    print(f"Walks 0 -> 0 with k={k_362:>3}: {count_walks_362(adj_362, 0, 0, k_362, MOD_362)}")

# 4. Benchmark
print("\n=== Benchmark (time in seconds) ===")
print(f"{'d':>3} {'n':>6} | {'Naive':>10} {'Binary':>10} {'Speedup':>9}")
random.seed(362)
for d_362 in [2, 4, 8, 16, 32]:
    A_362 = [[random.randint(0, 9) for _ in range(d_362)] for _ in range(d_362)]
    for e_362 in [4, 6, 8, 10, 12]:
        n_362 = 2 ** e_362
        t0_362 = time.perf_counter(); naive_mat_pow_362(A_362, n_362, MOD_362)
        t1_362 = time.perf_counter(); binary_mat_pow_362(A_362, n_362, MOD_362)
        t2_362 = time.perf_counter()
        tn_362, tb_362 = t1_362 - t0_362, t2_362 - t1_362
        print(f"{d_362:>3} {'2^' + str(e_362):>6} | {tn_362:>10.5f} {tb_362:>10.5f} {tn_362 / tb_362:>8.0f}x")
