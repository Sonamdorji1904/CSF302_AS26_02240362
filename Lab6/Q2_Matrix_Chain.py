"""
Lab 6 - Q2: Matrix Chain Multiplication
- Bottom-up DP : O(n^3)
- Brute force  : exponential (tries every parenthesisation)
Matrix Ai has dimensions d[i-1] x d[i].
"""
import random


# ---------- BOTTOM-UP DP ----------
def matrix_chain_362(d_362):
    n_362 = len(d_362) - 1
    m_362 = [[0] * (n_362 + 1) for _ in range(n_362 + 1)]   # min cost
    s_362 = [[0] * (n_362 + 1) for _ in range(n_362 + 1)]   # best split
    for length_362 in range(2, n_362 + 1):
        for i_362 in range(1, n_362 - length_362 + 2):
            j_362 = i_362 + length_362 - 1
            m_362[i_362][j_362] = float("inf")
            for k_362 in range(i_362, j_362):
                cost_362 = (m_362[i_362][k_362] + m_362[k_362 + 1][j_362]
                            + d_362[i_362 - 1] * d_362[k_362] * d_362[j_362])
                if cost_362 < m_362[i_362][j_362]:
                    m_362[i_362][j_362] = cost_362
                    s_362[i_362][j_362] = k_362
    return m_362[1][n_362], s_362


def parens_362(s_362, i_362, j_362):
    if i_362 == j_362:
        return f"A{i_362}"
    k_362 = s_362[i_362][j_362]
    return "(" + parens_362(s_362, i_362, k_362) + parens_362(s_362, k_362 + 1, j_362) + ")"


# ---------- BRUTE FORCE ----------
def brute_362(d_362, i_362, j_362):
    if i_362 == j_362:
        return 0
    return min(brute_362(d_362, i_362, k_362) + brute_362(d_362, k_362 + 1, j_362)
               + d_362[i_362 - 1] * d_362[k_362] * d_362[j_362]
               for k_362 in range(i_362, j_362))


# ---------- LEFT-TO-RIGHT ((A1A2)A3)... ----------
def left_to_right_362(d_362):
    cost_362 = 0
    for j_362 in range(2, len(d_362)):
        cost_362 += d_362[0] * d_362[j_362 - 1] * d_362[j_362]
    return cost_362


random.seed(362)
tests_362 = [[30, 35, 15, 5, 10, 20, 25], [5, 4, 6, 2, 7]]
for _ in range(5):
    tests_362.append([random.randint(2, 50) for _ in range(random.randint(4, 9))])  # 3..8 matrices

print("=== Matrix Chain Multiplication ===")
for d_362 in tests_362:
    n_362 = len(d_362) - 1
    best_362, s_362 = matrix_chain_362(d_362)
    brute_val_362 = brute_362(d_362, 1, n_362)
    ltr_362 = left_to_right_362(d_362)
    print(f"\nDimensions   : {d_362}  ({n_362} matrices)")
    print(f"Optimal order: {parens_362(s_362, 1, n_362)}")
    print(f"Optimal cost : {best_362:,}")
    print(f"Brute force  : {brute_val_362:,}  match={best_362 == brute_val_362}")
    print(f"Left-to-right: {ltr_362:,}  ({ltr_362 / best_362:.2f}x the optimal)")
