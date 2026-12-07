import random, time


# ---------- RANDOMIZED QUICKSELECT (k-th smallest, k from 1) ----------
def quickselect_362(a_362, k_362):
    while True:
        pivot_362 = random.choice(a_362)
        less_362 = [x for x in a_362 if x < pivot_362]
        equal_362 = [x for x in a_362 if x == pivot_362]
        if k_362 <= len(less_362):
            a_362 = less_362
        elif k_362 <= len(less_362) + len(equal_362):
            return pivot_362
        else:
            k_362 -= len(less_362) + len(equal_362)
            a_362 = [x for x in a_362 if x > pivot_362]


# ---------- MILLER-RABIN ----------
def miller_rabin_362(n_362, rounds_362=20):
    if n_362 < 4:
        return n_362 in (2, 3)
    if n_362 % 2 == 0:
        return False
    d_362, r_362 = n_362 - 1, 0
    while d_362 % 2 == 0:                       # n - 1 = 2^r * d, d odd
        d_362 //= 2
        r_362 += 1
    for _ in range(rounds_362):
        a_362 = random.randint(2, n_362 - 2)
        x_362 = pow(a_362, d_362, n_362)
        if x_362 in (1, n_362 - 1):
            continue
        for _ in range(r_362 - 1):
            x_362 = pow(x_362, 2, n_362)
            if x_362 == n_362 - 1:
                break
        else:
            return False                        # a is a witness: composite
    return True                                 # probably prime


# ---------- TRIAL DIVISION ----------
def trial_division_362(n_362):
    if n_362 < 2:
        return False
    if n_362 % 2 == 0:
        return n_362 == 2
    i_362 = 3
    while i_362 * i_362 <= n_362:
        if n_362 % i_362 == 0:
            return False
        i_362 += 2
    return True


random.seed(362)

# 1. Quickselect vs sorting
print("=== Quickselect vs sort-and-index (k = n // 2, the median) ===")
print(f"{'n':>9} | {'Quickselect (s)':>15} {'Sort (s)':>9} | same")
for n_362 in [10**4, 10**5, 10**6]:
    a_362 = [random.randint(0, 10**9) for _ in range(n_362)]
    k_362 = n_362 // 2
    t0_362 = time.perf_counter(); q_362 = quickselect_362(a_362, k_362)
    t1_362 = time.perf_counter(); s_362 = sorted(a_362)[k_362 - 1]
    t2_362 = time.perf_counter()
    print(f"{n_362:>9} | {t1_362 - t0_362:>15.4f} {t2_362 - t1_362:>9.4f} | {q_362 == s_362}")

# 2. Miller-Rabin vs trial division on 20 random 12-digit numbers
# (half are plain random numbers, half are the next prime after a random number,
#  so that both prime and composite cases are tested)
print("\n=== Miller-Rabin vs trial division (12-digit numbers) ===")
nums_362 = [random.randint(10**11, 10**12 - 1) for _ in range(10)]
for _ in range(10):
    x_362 = random.randint(10**11, 10**12 - 1)
    while not miller_rabin_362(x_362):
        x_362 += 1
    nums_362.append(x_362)
print(f"{'n':>14} | {'MR':>6} {'time(s)':>9} | {'Trial':>6} {'time(s)':>9} | agree")
t_mr_362 = t_td_362 = 0
for n_362 in nums_362:
    t0_362 = time.perf_counter(); mr_362 = miller_rabin_362(n_362)
    t1_362 = time.perf_counter(); td_362 = trial_division_362(n_362)
    t2_362 = time.perf_counter()
    t_mr_362 += t1_362 - t0_362; t_td_362 += t2_362 - t1_362
    print(f"{n_362:>14} | {str(mr_362):>6} {t1_362 - t0_362:>9.6f} | {str(td_362):>6} "
          f"{t2_362 - t1_362:>9.6f} | {mr_362 == td_362}")
print(f"Total time: Miller-Rabin {t_mr_362:.4f}s, trial division {t_td_362:.4f}s")

# 3. Carmichael number 561 = 3 * 11 * 17
print("\n=== Miller-Rabin with 1 round on 561 (Carmichael), 1000 runs ===")
wrong_362 = sum(miller_rabin_362(561, rounds_362=1) for _ in range(1000))
print(f"Answered 'prime' {wrong_362} times out of 1000 ({wrong_362 / 10:.1f}%)")
print("561 is composite. Miller-Rabin is wrong only when the random base is a")
print("'strong liar'; 561 has only 8 of them among 2..559 (8/558 = 1.4%), and the bound")
print("is at most 1/4 per round. A Fermat test would be fooled by every base coprime")
print("to 561, so Miller-Rabin is much more reliable on Carmichael numbers.")
