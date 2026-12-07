"""
Lab 6 - Q1: Rod Cutting
- Naive recursive : O(2^n)
- Top-down memo   : O(n^2)
- Bottom-up table : O(n^2)
"""
import time, sys

sys.setrecursionlimit(10000)

BASE_362 = [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]

def price_table_362(n_362):
    # p[0] = 0, p[1..10] from table, p[i] = 3*i for i > 10
    return [0] + [BASE_362[i_362 - 1] if i_362 <= 10 else 3 * i_362 for i_362 in range(1, n_362 + 1)]


# ---------- NAIVE RECURSIVE ----------
def naive_362(p_362, n_362, calls_362):
    calls_362[0] += 1
    if n_362 == 0:
        return 0
    best_362 = -1
    for i_362 in range(1, n_362 + 1):
        best_362 = max(best_362, p_362[i_362] + naive_362(p_362, n_362 - i_362, calls_362))
    return best_362


# ---------- TOP-DOWN MEMOIZED ----------
def memo_362(p_362, n_362, calls_362, r_362=None):
    if r_362 is None:
        r_362 = {}
    calls_362[0] += 1
    if n_362 in r_362:
        return r_362[n_362]
    if n_362 == 0:
        best_362 = 0
    else:
        best_362 = max(p_362[i_362] + memo_362(p_362, n_362 - i_362, calls_362, r_362)
                       for i_362 in range(1, n_362 + 1))
    r_362[n_362] = best_362
    return best_362


# ---------- BOTTOM-UP (with cut list) ----------
def bottom_up_362(p_362, n_362):
    r_362 = [0] * (n_362 + 1)       # best revenue
    s_362 = [0] * (n_362 + 1)       # size of first piece
    for j_362 in range(1, n_362 + 1):
        for i_362 in range(1, j_362 + 1):
            if p_362[i_362] + r_362[j_362 - i_362] > r_362[j_362]:
                r_362[j_362] = p_362[i_362] + r_362[j_362 - i_362]
                s_362[j_362] = i_362
    pieces_362, k_362 = [], n_362
    while k_362 > 0:
        pieces_362.append(s_362[k_362])
        k_362 -= s_362[k_362]
    return r_362[n_362], pieces_362


# 1. Revenue and pieces for n = 1..10
print("=== Max revenue and pieces (n = 1..10) ===")
print(f"{'n':>3} | {'Naive':>6} {'Memo':>6} {'Bottom-up':>10} | Pieces")
p_362 = price_table_362(10)
for n_362 in range(1, 11):
    a_362 = naive_362(p_362, n_362, [0])
    b_362 = memo_362(p_362, n_362, [0])
    c_362, pieces_362 = bottom_up_362(p_362, n_362)
    print(f"{n_362:>3} | {a_362:>6} {b_362:>6} {c_362:>10} | {pieces_362}")

# 2. Calls and time for n = 5..25
print("\n=== Recursive calls and time ===")
print(f"{'n':>3} | {'Naive calls':>12} {'time(s)':>9} | {'Memo calls':>10} {'time(s)':>9} | "
      f"{'Bottom-up calls':>15} {'time(s)':>9} | Revenue")
for n_362 in [5, 10, 15, 20, 25]:
    p_362 = price_table_362(n_362)
    c1_362 = [0]; t0_362 = time.perf_counter(); r1_362 = naive_362(p_362, n_362, c1_362)
    t1_362 = time.perf_counter() - t0_362
    c2_362 = [0]; t0_362 = time.perf_counter(); r2_362 = memo_362(p_362, n_362, c2_362)
    t2_362 = time.perf_counter() - t0_362
    t0_362 = time.perf_counter(); r3_362, _ = bottom_up_362(p_362, n_362)
    t3_362 = time.perf_counter() - t0_362
    assert r1_362 == r2_362 == r3_362
    print(f"{n_362:>3} | {c1_362[0]:>12} {t1_362:>9.5f} | {c2_362[0]:>10} {t2_362:>9.5f} | "
          f"{0:>15} {t3_362:>9.5f} | {r3_362}")

print("""
=== Analysis ===
Naive recursion solves the same subproblems again and again: it makes exactly 2^n
calls (33,554,432 for n = 25), so time doubles each time n grows by 1.
Memoization stores each answer, so each subproblem 0..n is solved once and every
later call is a lookup: 1 + n(n+1)/2 calls, i.e. O(n^2).
Bottom-up fills the table in a loop with no recursion at all (0 calls), also O(n^2),
and is the fastest because it has no function-call overhead.
""")
