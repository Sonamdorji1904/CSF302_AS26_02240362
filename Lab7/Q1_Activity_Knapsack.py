import random


# ---------- ACTIVITY SELECTION ----------
def select_362(acts_362, key_362):
    """Pick activities in the order given by key, keeping those that don't overlap."""
    chosen_362 = []
    for s_362, f_362 in sorted(acts_362, key=key_362):
        if all(f_362 <= cs_362 or s_362 >= cf_362 for cs_362, cf_362 in chosen_362):
            chosen_362.append((s_362, f_362))
    return sorted(chosen_362, key=lambda a: a[1])

def earliest_finish_362(acts_362):
    return select_362(acts_362, lambda a: a[1])

def earliest_start_362(acts_362):
    return select_362(acts_362, lambda a: a[0])

def shortest_362(acts_362):
    return select_362(acts_362, lambda a: a[1] - a[0])


# ---------- FRACTIONAL KNAPSACK ----------
def fractional_362(items_362, W_362):
    total_362, taken_362 = 0.0, []
    for v_362, w_362 in sorted(items_362, key=lambda it: it[0] / it[1], reverse=True):
        if W_362 == 0:
            break
        take_362 = min(w_362, W_362)
        total_362 += v_362 * take_362 / w_362
        W_362 -= take_362
        taken_362.append((v_362, w_362, take_362 / w_362))
    return total_362, taken_362


# ---------- 0/1 KNAPSACK: GREEDY and DP ----------
def greedy01_362(items_362, W_362):
    total_362 = 0
    for v_362, w_362 in sorted(items_362, key=lambda it: it[0] / it[1], reverse=True):
        if w_362 <= W_362:
            total_362 += v_362
            W_362 -= w_362
    return total_362

def dp01_362(items_362, W_362):
    best_362 = [0] * (W_362 + 1)
    for v_362, w_362 in items_362:
        for c_362 in range(W_362, w_362 - 1, -1):
            best_362[c_362] = max(best_362[c_362], best_362[c_362 - w_362] + v_362)
    return best_362[W_362]


random.seed(362)

# 1. Read activities from file
print("=== Activity Selection (earliest finish) ===")
with open("activities.txt") as f_362:
    acts_362 = [tuple(map(int, line.split())) for line in f_362 if line.strip()]
print("Activities:", acts_362)
sel_362 = earliest_finish_362(acts_362)
print(f"Selected ({len(sel_362)}):", sel_362)

# 2. Counterexamples by random testing
print("\n=== Other greedy rules vs earliest finish (random search) ===")
for name_362, rule_362 in [("Earliest start", earliest_start_362),
                           ("Shortest duration", shortest_362)]:
    while True:
        acts_362 = []
        for _ in range(random.randint(3, 5)):
            s_362 = random.randint(0, 10)
            acts_362.append((s_362, s_362 + random.randint(1, 6)))
        good_362, bad_362 = earliest_finish_362(acts_362), rule_362(acts_362)
        if len(bad_362) < len(good_362):
            break
    print(f"{name_362}: input {acts_362}")
    print(f"   earliest finish picks {len(good_362)}: {good_362}")
    print(f"   {name_362.lower()} picks {len(bad_362)}: {bad_362}")

# 3. Fractional knapsack
print("\n=== Fractional Knapsack ===")
items_362, W_362 = [(60, 10), (100, 20), (120, 30)], 50
total_362, taken_362 = fractional_362(items_362, W_362)
print(f"Items (value, weight): {items_362}, capacity = {W_362}")
for v_362, w_362, frac_362 in taken_362:
    print(f"   take {frac_362:.2f} of item (v={v_362}, w={w_362})")
print(f"Max value = {total_362:.2f}")

# 4. Greedy on 0/1 knapsack vs DP
print("\n=== 0/1 Knapsack: greedy (best v/w) vs DP, 1000 random inputs ===")
worst_362, worst_case_362 = 1.0, None
for _ in range(1000):
    items_362 = [(random.randint(1, 50), random.randint(1, 30)) for _ in range(random.randint(2, 8))]
    W_362 = random.randint(10, 60)
    g_362, d_362 = greedy01_362(items_362, W_362), dp01_362(items_362, W_362)
    if d_362 > 0 and g_362 / d_362 < worst_362:
        worst_362, worst_case_362 = g_362 / d_362, (items_362, W_362, g_362, d_362)
items_362, W_362, g_362, d_362 = worst_case_362
print(f"Worst ratio greedy/optimal = {worst_362:.3f}")
print(f"   items = {items_362}, W = {W_362}")
print(f"   greedy = {g_362}, DP optimal = {d_362}")
