"""
Lab 6 - Q3: Longest Common Subsequence
- DP table          : O(m*n) time, O(m*n) space
- Space-optimised   : O(m*n) time, O(n) space (two rows)
- Brute force       : O(2^m * n) (every subsequence of X)
"""
import random, time
from itertools import combinations


# ---------- DP TABLE ----------
def lcs_table_362(X_362, Y_362):
    m_362, n_362 = len(X_362), len(Y_362)
    c_362 = [[0] * (n_362 + 1) for _ in range(m_362 + 1)]
    for i_362 in range(1, m_362 + 1):
        for j_362 in range(1, n_362 + 1):
            if X_362[i_362 - 1] == Y_362[j_362 - 1]:
                c_362[i_362][j_362] = c_362[i_362 - 1][j_362 - 1] + 1
            else:
                c_362[i_362][j_362] = max(c_362[i_362 - 1][j_362], c_362[i_362][j_362 - 1])
    return c_362


# ---------- RECONSTRUCT ONE LCS ----------
def lcs_362(X_362, Y_362):
    c_362 = lcs_table_362(X_362, Y_362)
    i_362, j_362, out_362 = len(X_362), len(Y_362), []
    while i_362 > 0 and j_362 > 0:
        if X_362[i_362 - 1] == Y_362[j_362 - 1]:
            out_362.append(X_362[i_362 - 1]); i_362 -= 1; j_362 -= 1
        elif c_362[i_362 - 1][j_362] >= c_362[i_362][j_362 - 1]:
            i_362 -= 1
        else:
            j_362 -= 1
    return out_362[::-1]


# ---------- SPACE-OPTIMISED (two rows) ----------
def lcs_length_362(X_362, Y_362):
    prev_362 = [0] * (len(Y_362) + 1)
    for i_362 in range(1, len(X_362) + 1):
        curr_362 = [0] * (len(Y_362) + 1)
        for j_362 in range(1, len(Y_362) + 1):
            if X_362[i_362 - 1] == Y_362[j_362 - 1]:
                curr_362[j_362] = prev_362[j_362 - 1] + 1
            else:
                curr_362[j_362] = max(prev_362[j_362], curr_362[j_362 - 1])
        prev_362 = curr_362
    return prev_362[-1]


# ---------- BRUTE FORCE ----------
def is_subseq_362(s_362, Y_362):
    it_362 = iter(Y_362)
    return all(ch_362 in it_362 for ch_362 in s_362)

def lcs_brute_362(X_362, Y_362):
    best_362 = 0
    for k_362 in range(1, len(X_362) + 1):            # all 2^m subsequences of X
        for idx_362 in combinations(range(len(X_362)), k_362):
            if is_subseq_362([X_362[i_362] for i_362 in idx_362], Y_362):
                best_362 = max(best_362, k_362)
    return best_362


# 1. Table for ABCBDAB / BDCABA
X_362, Y_362 = "ABCBDAB", "BDCABA"
c_362 = lcs_table_362(X_362, Y_362)
print(f"=== LCS table for X = {X_362}, Y = {Y_362} ===")
print("      " + "  ".join(Y_362))
for i_362 in range(len(X_362) + 1):
    label_362 = " " if i_362 == 0 else X_362[i_362 - 1]
    print(f"{label_362}  " + "  ".join(str(v_362) for v_362 in c_362[i_362]))
print("One LCS          :", "".join(lcs_362(X_362, Y_362)))
print("Length (2 rows)  :", lcs_length_362(X_362, Y_362))

# 2. DP vs brute force
print("\n=== DP vs Brute force (random strings over 'ABCD') ===")
print(f"{'len':>4} | {'LCS':>4} {'DP (s)':>10} {'Brute (s)':>10}")
random.seed(362)
for n_362 in range(5, 19):
    A_362 = "".join(random.choice("ABCD") for _ in range(n_362))
    B_362 = "".join(random.choice("ABCD") for _ in range(n_362))
    t0_362 = time.perf_counter(); d_362 = lcs_length_362(A_362, B_362)
    td_362 = time.perf_counter() - t0_362
    t0_362 = time.perf_counter(); b_362 = lcs_brute_362(A_362, B_362)
    tb_362 = time.perf_counter() - t0_362
    assert d_362 == b_362
    print(f"{n_362:>4} | {d_362:>4} {td_362:>10.6f} {tb_362:>10.6f}")

# 3. Line diff of two files
print("\n=== Diff: file1.txt -> file2.txt ===")
with open("file1.txt") as f_362:
    a_362 = f_362.read().splitlines()
with open("file2.txt") as f_362:
    b_362 = f_362.read().splitlines()
common_362 = lcs_362(a_362, b_362)
i_362 = j_362 = 0
for line_362 in common_362 + [None]:              # None = flush the rest
    while i_362 < len(a_362) and a_362[i_362] != line_362:
        print(f"- {a_362[i_362]}"); i_362 += 1
    while j_362 < len(b_362) and b_362[j_362] != line_362:
        print(f"+ {b_362[j_362]}"); j_362 += 1
    if line_362 is not None:
        print(f"  {line_362}"); i_362 += 1; j_362 += 1
