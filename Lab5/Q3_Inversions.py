import random, time

LIMIT_362 = 60   # seconds


# ---------- BRUTE FORCE ----------
def brute_inv_362(a_362, limit_362=None):
    n_362, count_362 = len(a_362), 0
    start_362 = time.perf_counter()
    for i_362 in range(n_362):
        x_362 = a_362[i_362]
        for j_362 in range(i_362 + 1, n_362):
            if x_362 > a_362[j_362]:
                count_362 += 1
        if limit_362 and time.perf_counter() - start_362 > limit_362:
            return None                         # stopped: too slow
    return count_362


# ---------- MERGE-SORT BASED ----------
def merge_inv_362(a_362):
    if len(a_362) <= 1:
        return a_362, 0
    mid_362 = len(a_362) // 2
    left_362, c1_362 = merge_inv_362(a_362[:mid_362])
    right_362, c2_362 = merge_inv_362(a_362[mid_362:])
    merged_362, i_362, j_362, count_362 = [], 0, 0, c1_362 + c2_362
    while i_362 < len(left_362) and j_362 < len(right_362):
        if left_362[i_362] <= right_362[j_362]:
            merged_362.append(left_362[i_362]); i_362 += 1
        else:
            merged_362.append(right_362[j_362]); j_362 += 1
            count_362 += len(left_362) - i_362   # all remaining left items > right item
    merged_362.extend(left_362[i_362:])
    merged_362.extend(right_362[j_362:])
    return merged_362, count_362

def count_inv_362(a_362):
    return merge_inv_362(a_362)[1]


random.seed(362)

# 1. Verify
print("=== Verification on random arrays ===")
ok_362 = True
for n_362 in [0, 1, 5, 10, 100, 500, 1000, 2000]:
    a_362 = [random.randint(0, 1000) for _ in range(n_362)]
    b_362, m_362 = brute_inv_362(a_362), count_inv_362(a_362)
    ok_362 &= b_362 == m_362
    print(f"n={n_362:>5}: brute={b_362:>8}  merge={m_362:>8}  match={b_362 == m_362}")
print("All match:", ok_362)

# 2. Timing
print(f"\n=== Timing (brute force stopped after {LIMIT_362}s) ===")
print(f"{'n':>9} | {'Brute (s)':>12} {'Merge (s)':>10} {'Inversions':>14}")
brute_on_362 = True
for n_362 in [1000, 2000, 5000, 10_000, 20_000, 50_000, 100_000, 200_000, 500_000, 1_000_000]:
    a_362 = [random.randint(0, 10**9) for _ in range(n_362)]
    t0_362 = time.perf_counter(); inv_362 = count_inv_362(a_362)
    tm_362 = time.perf_counter() - t0_362
    if brute_on_362:
        t0_362 = time.perf_counter(); b_362 = brute_inv_362(a_362, LIMIT_362)
        tb_362 = time.perf_counter() - t0_362
        if b_362 is None:
            brute_s_362, brute_on_362 = f">{LIMIT_362} stop", False
        else:
            brute_s_362 = f"{tb_362:.4f}"
    else:
        brute_s_362 = "skipped"
    print(f"{n_362:>9} | {brute_s_362:>12} {tm_362:>10.4f} {inv_362:>14}")

# 3. Kendall tau distance between two users' movie rankings
print("\n=== Kendall Tau Distance (10 movies) ===")
print("Rank the movies 1-10 (1 = best). Enter 10 numbers separated by spaces,")
print("the i-th number is the rank given to movie i.")

def read_ranking_362(user_362):
    while True:
        try:
            r_362 = list(map(int, input(f"User {user_362} ranks: ").split()))
            if sorted(r_362) == list(range(1, 11)):
                return r_362
        except ValueError:
            pass
        print("  Invalid: enter each number 1-10 exactly once.")

u1_362 = read_ranking_362(1)
u2_362 = read_ranking_362(2)
print("User 1:", u1_362)
print("User 2:", u2_362)

# order the movies by user 1's ranking, then read user 2's ranks in that order
order_362 = sorted(range(10), key=lambda m: u1_362[m])
seq_362 = [u2_362[m] for m in order_362]
dist_362 = count_inv_362(seq_362)
max_pairs_362 = 10 * 9 // 2
print(f"Kendall tau distance = {dist_362} (out of {max_pairs_362} pairs)")
print(f"Similarity = {1 - dist_362 / max_pairs_362:.2f}  "
      f"(Kendall tau coefficient = {1 - 2 * dist_362 / max_pairs_362:.2f})")
