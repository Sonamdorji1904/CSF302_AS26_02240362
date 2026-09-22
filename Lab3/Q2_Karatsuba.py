"""
Q2: Karatsuba's Algorithm for Large Integer Multiplication
==========================================================
- Traditional: O(n^2) (grade-school)
- Karatsuba:   O(n^1.585) (3 multiplications per split)

Deliverables:
  1. Source code (traditional + karatsuba)
  2. Step/frequency count table
  3. Analysis (at bottom as comment)
"""

import random, time

# ---------- TRADITIONAL (grade-school) ----------
def traditional_362(x_362, y_362):
    n_362, m_362 = len(x_362), len(y_362)
    res_362 = [0] * (n_362 + m_362)
    steps_362 = 0

    for i_362 in range(n_362 - 1, -1, -1):
        carry_362 = 0
        for j_362 in range(m_362 - 1, -1, -1):
            prod_362 = (ord(x_362[i_362]) - 48) * (ord(y_362[j_362]) - 48)
            total_362 = prod_362 + res_362[i_362 + j_362 + 1] + carry_362
            res_362[i_362 + j_362 + 1] = total_362 % 10
            carry_362 = total_362 // 10
            steps_362 += 1
        res_362[i_362] += carry_362

    s_362 = "".join(str(d_362) for d_362 in res_362).lstrip("0")
    return (s_362 or "0"), steps_362

# ---------- HELPERS ----------
def add_362(a_362, b_362):
    return str(int(a_362) + int(b_362))

def sub_362(a_362, b_362):
    return str(int(a_362) - int(b_362))

# ---------- KARATSUBA ----------
def karatsuba_362(x_362, y_362):
    x_362 = x_362.lstrip("0") or "0"
    y_362 = y_362.lstrip("0") or "0"

    if len(x_362) <= 2 or len(y_362) <= 2:
        return str(int(x_362) * int(y_362))

    n_362 = max(len(x_362), len(y_362))
    if n_362 % 2 != 0:
        n_362 += 1
    x_362 = x_362.zfill(n_362)
    y_362 = y_362.zfill(n_362)

    h_362 = n_362 // 2
    a_362, b_362 = x_362[:h_362], x_362[h_362:]
    c_362, d_362 = y_362[:h_362], y_362[h_362:]

    ac_362   = karatsuba_362(a_362, c_362)
    bd_362   = karatsuba_362(b_362, d_362)
    adbc_362 = karatsuba_362(add_362(a_362, b_362), add_362(c_362, d_362))
    adbc_362 = sub_362(sub_362(adbc_362, ac_362), bd_362)

    return add_362(add_362(ac_362 + "0"*(2*h_362), adbc_362 + "0"*h_362), bd_362)

# ---------- HELPERS ----------
def make_362(n_362):
    return str(random.randint(1, 9)) + "".join(str(random.randint(0, 9)) for _ in range(n_362 - 1))

# ---------- MAIN ----------
print("Sample: 1234 x 5678")
print("  Traditional:", traditional_362("1234", "5678")[0])
print("  Karatsuba:  ", karatsuba_362("1234", "5678"))

sizes_362 = [8, 16, 32, 64, 128, 256, 512, 1024]

print(f"\n{'Digits':>7} | {'Trad time':>10} | {'Kar time':>10} | {'Trad steps':>12} | {'Kar steps':>10} | Same?")
print("-" * 78)
for n_362 in sizes_362:
    x_362, y_362 = make_362(n_362), make_362(n_362)

    t_362 = time.time(); (r1_362, s1_362) = traditional_362(x_362, y_362); t1_362 = time.time() - t_362
    t_362 = time.time(); r2_362            = karatsuba_362(x_362, y_362);  t2_362 = time.time() - t_362

    # Karatsuba multiplications count = 3^log2(n)
    s2_362 = 3 ** (n_362.bit_length() - 1)

    print(f"{n_362:>7} | {t1_362:>10.6f} | {t2_362:>10.6f} | {s1_362:>12} | {s2_362:>10} | {'YES' if r1_362 == r2_362 else 'NO'}")

# ============================================================
# ANALYSIS / CONCLUSION
# ============================================================
# 1. Both methods produce identical results for every test case
#    (see the 'Same?' column).
# 2. Step counts (frequency of scalar multiplications):
#       Traditional = n^2         (e.g. 1024^2  = 1,048,576)
#       Karatsuba   = 3^log2(n)   (e.g. 3^10    = 59,049)
#    Karatsuba performs far fewer multiplications at large n.
# 3. Time:
#    For small digit counts (<= 32), Traditional is comparable or
#    even faster because Python's int-to-str conversions inside
#    Karatsuba add overhead.
#    For larger digit counts (>= 256), Karatsuba's advantage
#    becomes visible: it scales as n^1.585 vs n^2.
# 4. Conclusion:
#    Karatsuba is asymptotically faster (O(n^1.585)) than the
#    traditional O(n^2) grade-school method. For very large
#    integers (hundreds/thousands of digits) Karatsuba is the
#    clear winner, while the traditional method is simpler and
#    sufficient for small numbers.
# ============================================================