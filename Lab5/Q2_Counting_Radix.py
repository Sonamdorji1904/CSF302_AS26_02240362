import random, time
import matplotlib.pyplot as plt


# ---------- STABLE COUNTING SORT (keys 0..k) ----------
def counting_sort_362(a_362, k_362, key_362=lambda x: x):
    count_362 = [0] * (k_362 + 1)
    for x_362 in a_362:
        count_362[key_362(x_362)] += 1
    for i_362 in range(1, k_362 + 1):          # prefix sums = end positions
        count_362[i_362] += count_362[i_362 - 1]
    out_362 = [None] * len(a_362)
    for x_362 in reversed(a_362):              # right-to-left keeps it stable
        count_362[key_362(x_362)] -= 1
        out_362[count_362[key_362(x_362)]] = x_362
    return out_362


# ---------- LSD RADIX SORT ----------
def radix_sort_362(a_362, base_362=10):
    if not a_362:
        return a_362
    max_362 = max(a_362)
    exp_362 = 1
    while max_362 // exp_362 > 0:
        a_362 = counting_sort_362(a_362, base_362 - 1,
                                  lambda x, e=exp_362: (x // e) % base_362)
        exp_362 *= base_362
    return a_362


# ---------- MERGE SORT (Lab 1) ----------
def merge_362(left_362, right_362):
    result_362 = []
    i_362 = j_362 = 0
    while i_362 < len(left_362) and j_362 < len(right_362):
        if left_362[i_362] <= right_362[j_362]:
            result_362.append(left_362[i_362]); i_362 += 1
        else:
            result_362.append(right_362[j_362]); j_362 += 1
    result_362.extend(left_362[i_362:])
    result_362.extend(right_362[j_362:])
    return result_362

def merge_sort_362(arr_362):
    if len(arr_362) <= 1:
        return arr_362
    mid_362 = len(arr_362) // 2
    return merge_362(merge_sort_362(arr_362[:mid_362]), merge_sort_362(arr_362[mid_362:]))


def timeit_362(fn_362, *args_362):
    t0_362 = time.perf_counter()
    res_362 = fn_362(*args_362)
    return time.perf_counter() - t0_362, res_362


random.seed(362)

# 1. Stability check
print("=== Stability: sort (key, original index) pairs by key ===")
keys_362 = [3, 1, 2, 3, 1, 0, 2, 1]
pairs_362 = [(k_362, i_362) for i_362, k_362 in enumerate(keys_362)]
print("Input :", pairs_362)
out_362 = counting_sort_362(pairs_362, 3, lambda p: p[0])
print("Output:", out_362)
stable_362 = all(out_362[i][1] < out_362[i + 1][1]
                 for i in range(len(out_362) - 1) if out_362[i][0] == out_362[i + 1][0])
print("Equal keys keep original order (stable):", stable_362)

# 2. Counting sort, n fixed, vary k
print("\n=== n = 100,000, vary k (seconds) ===")
print(f"{'k':>10} | {'Counting':>9} {'Radix10':>9} {'Radix256':>9} {'Merge':>9}")
n_362 = 100_000
ks_362 = [10, 10**3, 10**5, 10**7]
res_k_362 = {"Counting": [], "Radix base 10": [], "Radix base 256": [], "Merge sort": []}
for k_362 in ks_362:
    a_362 = [random.randint(0, k_362) for _ in range(n_362)]
    expect_362 = sorted(a_362)
    t1_362, r1_362 = timeit_362(counting_sort_362, a_362, k_362)
    t2_362, r2_362 = timeit_362(radix_sort_362, a_362, 10)
    t3_362, r3_362 = timeit_362(radix_sort_362, a_362, 256)
    t4_362, r4_362 = timeit_362(merge_sort_362, a_362)
    assert r1_362 == r2_362 == r3_362 == r4_362 == expect_362
    for name_362, t_362 in zip(res_k_362, [t1_362, t2_362, t3_362, t4_362]):
        res_k_362[name_362].append(t_362)
    print(f"{k_362:>10} | {t1_362:>9.4f} {t2_362:>9.4f} {t3_362:>9.4f} {t4_362:>9.4f}")

# 3. Radix vs merge, k fixed, vary n
print("\n=== k = 10^9, vary n (seconds) ===")
print(f"{'n':>10} | {'Radix10':>9} {'Radix256':>9} {'Merge':>9}")
ns_362 = [10_000, 50_000, 100_000, 500_000, 1_000_000]
res_n_362 = {"Radix base 10": [], "Radix base 256": [], "Merge sort": []}
for n_362 in ns_362:
    a_362 = [random.randint(0, 10**9) for _ in range(n_362)]
    t2_362, r2_362 = timeit_362(radix_sort_362, a_362, 10)
    t3_362, r3_362 = timeit_362(radix_sort_362, a_362, 256)
    t4_362, r4_362 = timeit_362(merge_sort_362, a_362)
    assert r2_362 == r3_362 == r4_362
    for name_362, t_362 in zip(res_n_362, [t2_362, t3_362, t4_362]):
        res_n_362[name_362].append(t_362)
    print(f"{n_362:>10} | {t2_362:>9.4f} {t3_362:>9.4f} {t4_362:>9.4f}")

# 4. Plot
fig_362, (ax1_362, ax2_362) = plt.subplots(1, 2, figsize=(12, 5))
for name_362, ts_362 in res_k_362.items():
    ax1_362.plot(ks_362, ts_362, marker="o", label=name_362)
ax1_362.set(xscale="log", xlabel="k (max key)", ylabel="time (s)", title="n = 100,000, vary k")
ax1_362.legend(); ax1_362.grid(alpha=0.3)
for name_362, ts_362 in res_n_362.items():
    ax2_362.plot(ns_362, ts_362, marker="o", label=name_362)
ax2_362.set(xlabel="n", ylabel="time (s)", title="k = 10^9, vary n")
ax2_362.legend(); ax2_362.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("Q2_Graph.png", dpi=120)
print("\nGraph saved to Q2_Graph.png")

print("""
=== Analysis ===
Counting sort wins when k is small compared with n (k <= n): it is O(n + k) with no
comparisons. It loses when k is much larger than n (k = 10^7 for n = 10^5), because
it must allocate and scan a count array of size k.
Radix sort keeps the count array small (size = base), so it works for k = 10^9.
Base 256 needs only 4 passes for 10^9 instead of 10 passes for base 10, so it is
faster. Radix base 256 beats merge sort at every n here: its cost is d*(n + base)
while merge sort is n log n. Radix base 10 is slower in Python because 10 passes
of counting sort cost more than log n comparisons at these sizes.
""")
