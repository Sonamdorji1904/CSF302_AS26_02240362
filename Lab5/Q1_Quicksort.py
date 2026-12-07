import random, time, sys

sys.setrecursionlimit(10000)


# ---------- LOMUTO (last element pivot) ----------
def lomuto_362(a_362):
    cnt_362 = [0]

    def partition_362(lo_362, hi_362):
        pivot_362 = a_362[hi_362]
        i_362 = lo_362 - 1
        for j_362 in range(lo_362, hi_362):
            cnt_362[0] += 1
            if a_362[j_362] <= pivot_362:
                i_362 += 1
                a_362[i_362], a_362[j_362] = a_362[j_362], a_362[i_362]
        a_362[i_362 + 1], a_362[hi_362] = a_362[hi_362], a_362[i_362 + 1]
        return i_362 + 1

    def sort_362(lo_362, hi_362):
        while lo_362 < hi_362:
            p_362 = partition_362(lo_362, hi_362)
            if p_362 - lo_362 < hi_362 - p_362:      # left smaller
                sort_362(lo_362, p_362 - 1)
                lo_362 = p_362 + 1
            else:
                sort_362(p_362 + 1, hi_362)
                hi_362 = p_362 - 1

    sort_362(0, len(a_362) - 1)
    return cnt_362[0]


# ---------- HOARE (first element pivot) ----------
def hoare_362(a_362):
    cnt_362 = [0]

    def partition_362(lo_362, hi_362):
        pivot_362 = a_362[lo_362]
        i_362, j_362 = lo_362 - 1, hi_362 + 1
        while True:
            i_362 += 1
            cnt_362[0] += 1
            while a_362[i_362] < pivot_362:
                i_362 += 1
                cnt_362[0] += 1
            j_362 -= 1
            cnt_362[0] += 1
            while a_362[j_362] > pivot_362:
                j_362 -= 1
                cnt_362[0] += 1
            if i_362 >= j_362:
                return j_362
            a_362[i_362], a_362[j_362] = a_362[j_362], a_362[i_362]

    def sort_362(lo_362, hi_362):
        while lo_362 < hi_362:
            p_362 = partition_362(lo_362, hi_362)
            if p_362 - lo_362 < hi_362 - p_362:
                sort_362(lo_362, p_362)
                lo_362 = p_362 + 1
            else:
                sort_362(p_362 + 1, hi_362)
                hi_362 = p_362

    sort_362(0, len(a_362) - 1)
    return cnt_362[0]


# ---------- RANDOMISED (random pivot, Lomuto partition) ----------
def randomised_362(a_362):
    cnt_362 = [0]

    def partition_362(lo_362, hi_362):
        r_362 = random.randint(lo_362, hi_362)
        a_362[r_362], a_362[hi_362] = a_362[hi_362], a_362[r_362]
        pivot_362 = a_362[hi_362]
        i_362 = lo_362 - 1
        for j_362 in range(lo_362, hi_362):
            cnt_362[0] += 1
            if a_362[j_362] <= pivot_362:
                i_362 += 1
                a_362[i_362], a_362[j_362] = a_362[j_362], a_362[i_362]
        a_362[i_362 + 1], a_362[hi_362] = a_362[hi_362], a_362[i_362 + 1]
        return i_362 + 1

    def sort_362(lo_362, hi_362):
        while lo_362 < hi_362:
            p_362 = partition_362(lo_362, hi_362)
            if p_362 - lo_362 < hi_362 - p_362:
                sort_362(lo_362, p_362 - 1)
                lo_362 = p_362 + 1
            else:
                sort_362(p_362 + 1, hi_362)
                hi_362 = p_362 - 1

    sort_362(0, len(a_362) - 1)
    return cnt_362[0]


# ---------- THREE-WAY / Dutch national flag (random pivot) ----------
def three_way_362(a_362):
    cnt_362 = [0]

    def sort_362(lo_362, hi_362):
        while lo_362 < hi_362:
            pivot_362 = a_362[random.randint(lo_362, hi_362)]
            lt_362, i_362, gt_362 = lo_362, lo_362, hi_362
            while i_362 <= gt_362:
                cnt_362[0] += 1
                if a_362[i_362] < pivot_362:
                    a_362[lt_362], a_362[i_362] = a_362[i_362], a_362[lt_362]
                    lt_362 += 1; i_362 += 1
                else:
                    cnt_362[0] += 1
                    if a_362[i_362] > pivot_362:
                        a_362[i_362], a_362[gt_362] = a_362[gt_362], a_362[i_362]
                        gt_362 -= 1
                    else:
                        i_362 += 1
            # [lo, lt-1] < pivot, [lt, gt] == pivot, [gt+1, hi] > pivot
            if lt_362 - lo_362 < hi_362 - gt_362:
                sort_362(lo_362, lt_362 - 1)
                lo_362 = gt_362 + 1
            else:
                sort_362(gt_362 + 1, hi_362)
                hi_362 = lt_362 - 1

    sort_362(0, len(a_362) - 1)
    return cnt_362[0]


# ---------- INPUTS ----------
def make_input_362(kind_362, n_362):
    if kind_362 == "random":
        return [random.randint(0, 10**6) for _ in range(n_362)]
    if kind_362 == "sorted":
        return list(range(n_362))
    if kind_362 == "reverse":
        return list(range(n_362, 0, -1))
    return [random.randint(0, 9) for _ in range(n_362)]   # duplicates


# ---------- EXPERIMENT ----------
random.seed(362)
variants_362 = [("Lomuto", lomuto_362), ("Hoare", hoare_362),
                ("Randomised", randomised_362), ("Three-way", three_way_362)]
kinds_362 = ["random", "sorted", "reverse", "duplicates"]
sizes_362 = [1000, 2000, 4000, 8000, 16000]

for kind_362 in kinds_362:
    print(f"\n=== Input: {kind_362} ===")
    print(f"{'n':>6} | " + " | ".join(f"{name_362:>22}" for name_362, _ in variants_362))
    print(f"{'':>6} | " + " | ".join(f"{'comps':>11} {'time(s)':>10}" for _ in variants_362))
    for n_362 in sizes_362:
        base_362 = make_input_362(kind_362, n_362)
        row_362 = []
        for name_362, fn_362 in variants_362:
            arr_362 = base_362[:]
            t0_362 = time.perf_counter()
            c_362 = fn_362(arr_362)
            t_362 = time.perf_counter() - t0_362
            assert arr_362 == sorted(base_362)
            row_362.append(f"{c_362:>11} {t_362:>10.4f}")
        print(f"{n_362:>6} | " + " | ".join(row_362))

print("""
=== Analysis ===
Lomuto (last pivot)   : Theta(n^2) on sorted and reverse input (pivot is always the
                        max/min, so one side is empty) and on many duplicates (all
                        elements equal to the pivot go to one side).
                        
Hoare (first pivot)   : Theta(n^2) on sorted and reverse input (pivot is the min/max).
                        Fine on duplicates, because i and j both stop on equal keys
                        and split equal elements evenly.
                        
Randomised (Lomuto)   : Random pivot fixes sorted/reverse (expected n log n), but it
                        still degrades on many duplicates, because Lomuto sends every
                        key equal to the pivot to the same side.
                        
Three-way (random)    : n log n on all four inputs. Equal keys are grouped in the
                        middle and never touched again, so duplicates make it faster.
                        
Doubling n multiplies time by ~4 in the Theta(n^2) cases and by ~2 otherwise.
""")
