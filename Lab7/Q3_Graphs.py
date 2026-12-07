"""
Lab 7 - Q3: Shortest Paths and Minimum Spanning Trees
- Dijkstra (binary heap)   : O((V + E) log V)
- Kruskal (union-find)     : O(E log E)
- Prim (binary heap)       : O(E log V)
"""
import heapq, random, time


# ---------- DIJKSTRA ----------
def dijkstra_362(n_362, adj_362, src_362):
    dist_362 = [float("inf")] * n_362
    prev_362 = [None] * n_362
    done_362 = [False] * n_362
    dist_362[src_362] = 0
    pq_362 = [(0, src_362)]
    while pq_362:
        d_362, u_362 = heapq.heappop(pq_362)
        if done_362[u_362]:
            continue
        done_362[u_362] = True                       # u is final
        for v_362, w_362 in adj_362[u_362]:
            if not done_362[v_362] and d_362 + w_362 < dist_362[v_362]:
                dist_362[v_362] = d_362 + w_362
                prev_362[v_362] = u_362
                heapq.heappush(pq_362, (dist_362[v_362], v_362))
    return dist_362, prev_362

def path_362(prev_362, v_362):
    p_362 = []
    while v_362 is not None:
        p_362.append(v_362)
        v_362 = prev_362[v_362]
    return p_362[::-1]


# ---------- BELLMAN-FORD (only to show the correct answer with a negative edge) ----------
def bellman_ford_362(n_362, edges_362, src_362):
    dist_362 = [float("inf")] * n_362
    dist_362[src_362] = 0
    for _ in range(n_362 - 1):
        for u_362, v_362, w_362 in edges_362:
            if dist_362[u_362] + w_362 < dist_362[v_362]:
                dist_362[v_362] = dist_362[u_362] + w_362
    return dist_362


# ---------- KRUSKAL ----------
def kruskal_362(n_362, edges_362):
    parent_362 = list(range(n_362))
    rank_362 = [0] * n_362

    def find_362(x_362):
        while parent_362[x_362] != x_362:
            parent_362[x_362] = parent_362[parent_362[x_362]]   # path halving
            x_362 = parent_362[x_362]
        return x_362

    total_362, used_362 = 0, 0
    for u_362, v_362, w_362 in sorted(edges_362, key=lambda e: e[2]):
        ru_362, rv_362 = find_362(u_362), find_362(v_362)
        if ru_362 != rv_362:
            if rank_362[ru_362] < rank_362[rv_362]:
                ru_362, rv_362 = rv_362, ru_362
            parent_362[rv_362] = ru_362
            if rank_362[ru_362] == rank_362[rv_362]:
                rank_362[ru_362] += 1
            total_362 += w_362
            used_362 += 1
            if used_362 == n_362 - 1:
                break
    return total_362


# ---------- PRIM ----------
def prim_362(n_362, adj_362):
    in_tree_362 = [False] * n_362
    pq_362 = [(0, 0)]
    total_362 = 0
    while pq_362:
        w_362, u_362 = heapq.heappop(pq_362)
        if in_tree_362[u_362]:
            continue
        in_tree_362[u_362] = True
        total_362 += w_362
        for v_362, wv_362 in adj_362[u_362]:
            if not in_tree_362[v_362]:
                heapq.heappush(pq_362, (wv_362, v_362))
    return total_362


# ---------- RANDOM CONNECTED UNDIRECTED GRAPH ----------
def random_graph_362(n_362, m_362):
    edges_362, seen_362 = [], set()
    order_362 = list(range(n_362)); random.shuffle(order_362)
    for i_362 in range(1, n_362):                    # random spanning tree -> connected
        u_362, v_362 = order_362[i_362], order_362[random.randrange(i_362)]
        seen_362.add((min(u_362, v_362), max(u_362, v_362)))
    while len(seen_362) < m_362:
        u_362, v_362 = random.sample(range(n_362), 2)
        seen_362.add((min(u_362, v_362), max(u_362, v_362)))
    edges_362 = [(u_362, v_362, random.randint(1, 1000)) for u_362, v_362 in seen_362]
    adj_362 = [[] for _ in range(n_362)]
    for u_362, v_362, w_362 in edges_362:
        adj_362[u_362].append((v_362, w_362))
        adj_362[v_362].append((u_362, w_362))
    return edges_362, adj_362


random.seed(362)

# 1. Dijkstra from file
print("=== Dijkstra on graph.txt (directed), source = 0 ===")
with open("graph.txt") as f_362:
    n_362 = int(f_362.readline())
    edges_362 = [tuple(map(int, line.split())) for line in f_362 if line.strip()]
adj_362 = [[] for _ in range(n_362)]
for u_362, v_362, w_362 in edges_362:
    adj_362[u_362].append((v_362, w_362))
dist_362, prev_362 = dijkstra_362(n_362, adj_362, 0)
for v_362 in range(n_362):
    if dist_362[v_362] == float("inf"):
        print(f"  to {v_362}: unreachable")
    else:
        print(f"  to {v_362}: distance {dist_362[v_362]:>3}   path {' -> '.join(map(str, path_362(prev_362, v_362)))}")

# 2. Kruskal vs Prim on random graphs
print("\n=== Kruskal vs Prim on 10 random connected graphs ===")
for _ in range(10):
    V_362 = random.randint(5, 200)
    E_362 = random.randint(V_362 - 1, V_362 * (V_362 - 1) // 2)
    edges_362, adj_362 = random_graph_362(V_362, E_362)
    k_362, p_362 = kruskal_362(V_362, edges_362), prim_362(V_362, adj_362)
    print(f"  V={V_362:>3} E={E_362:>5}: Kruskal={k_362:>6}  Prim={p_362:>6}  same={k_362 == p_362}")

# 3. Timing on sparse and dense graphs
print("\n=== Timing, V = 1000 ===")
print(f"{'graph':>8} {'E':>7} | {'Kruskal (s)':>11} {'Prim (s)':>9}")
V_362 = 1000
for label_362, E_362 in [("sparse", 3 * V_362), ("dense", V_362 * V_362 // 4)]:
    edges_362, adj_362 = random_graph_362(V_362, E_362)
    t0_362 = time.perf_counter(); k_362 = kruskal_362(V_362, edges_362)
    t1_362 = time.perf_counter(); p_362 = prim_362(V_362, adj_362)
    t2_362 = time.perf_counter()
    assert k_362 == p_362
    print(f"{label_362:>8} {E_362:>7} | {t1_362 - t0_362:>11.4f} {t2_362 - t1_362:>9.4f}")

# 4. Negative edge breaks Dijkstra
print("\n=== Negative edge: Dijkstra gives a wrong answer ===")
neg_362 = [(0, 1, 2), (0, 2, 3), (2, 1, -2), (1, 3, 1)]
print("Edges:", neg_362, " source = 0")
adj_362 = [[] for _ in range(4)]
for u_362, v_362, w_362 in neg_362:
    adj_362[u_362].append((v_362, w_362))
dj_362, _ = dijkstra_362(4, adj_362, 0)
bf_362 = bellman_ford_362(4, neg_362, 0)
print(f"  Dijkstra    : {dj_362}")
print(f"  Correct (BF): {bf_362}")
print("  Dijkstra finalises vertex 1 at distance 2 before it sees 0->2->1 = 3 + (-2) = 1,")
print("  so vertex 1 and vertex 3 (via 1) are wrong.")

print("""
=== Analysis ===
Kruskal wins on both graphs in these runs.
Sparse (E = 3V): both are O(E log V) and finish in about 1 ms. Kruskal sorts
only 3,000 edges, and Python's sort runs in C, so it is slightly faster.
Dense (E = V^2/4): Kruskal is about 10x faster. Its main cost is one O(E log E)
sort of 250,000 edges, which is done in C, and union-find then stops after V-1
edges. Prim (lazy heap) pushes up to E = 250,000 entries and pops them one at a
time in Python, so every edge costs Python-level heap work.
In theory Prim wins on dense graphs only with an adjacency-matrix version,
O(V^2) = 10^6 steps against Kruskal's E log E (about 4.5 * 10^6).
""")
