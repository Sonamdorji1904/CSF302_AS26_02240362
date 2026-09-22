import random

def minmax_362(A, lo_362, hi_362, counter_362):
    if lo_362 == hi_362:
        return A[lo_362], A[lo_362]

    if hi_362 - lo_362 == 1:
        counter_362[0] += 1
        return (A[lo_362], A[hi_362]) if A[lo_362] < A[hi_362] else (A[hi_362], A[lo_362])

    mid_362 = (lo_362 + hi_362) // 2
    min1_362, max1_362 = minmax_362(A, lo_362, mid_362, counter_362)
    min2_362, max2_362 = minmax_362(A, mid_362 + 1, hi_362, counter_362)

    counter_362[0] += 2
    minVal_362 = min(min1_362, min2_362)
    maxVal_362 = max(max1_362, max2_362)

    return minVal_362, maxVal_362


print(f"{'n':>6} | {'Measured':>10} | {'Predicted (3n/2 - 2)':>20} | {'Naive (2n - 2)':>15}")
print("-" * 62)

for n in [8, 64, 512, 4096]:
    A = random.sample(range(1, 10 * n), n)
    counter_362 = [0]
    minmax_362(A, 0, n - 1, counter_362)

    predicted = (3 * n) // 2 - 2
    naive = 2 * n - 2

    print(f"{n:>6} | {counter_362[0]:>10} | {predicted:>20} | {naive:>15}")


