import heapq
from collections import Counter


# ---------- BUILD TREE ----------
def build_tree_362(text_362):
    freq_362 = Counter(text_362)
    # heap items: (frequency, tie-breaker, node); node = char or (left, right)
    heap_362 = [(f_362, i_362, ch_362) for i_362, (ch_362, f_362) in enumerate(freq_362.items())]
    heapq.heapify(heap_362)
    count_362 = len(heap_362)
    while len(heap_362) > 1:
        f1_362, _, a_362 = heapq.heappop(heap_362)
        f2_362, _, b_362 = heapq.heappop(heap_362)
        heapq.heappush(heap_362, (f1_362 + f2_362, count_362, (a_362, b_362)))
        count_362 += 1
    return heap_362[0][2], freq_362


# ---------- CODE TABLE ----------
def make_codes_362(node_362, prefix_362="", codes_362=None):
    if codes_362 is None:
        codes_362 = {}
    if isinstance(node_362, str):
        codes_362[node_362] = prefix_362 or "0"     # single-character text
    else:
        make_codes_362(node_362[0], prefix_362 + "0", codes_362)
        make_codes_362(node_362[1], prefix_362 + "1", codes_362)
    return codes_362


# ---------- ENCODE / DECODE ----------
def encode_362(text_362, codes_362):
    return "".join(codes_362[ch_362] for ch_362 in text_362)

def decode_362(bits_362, root_362):
    if isinstance(root_362, str):                 # single-character text
        return root_362 * len(bits_362)
    out_362, node_362 = [], root_362
    for b_362 in bits_362:
        node_362 = node_362[0] if b_362 == "0" else node_362[1]
        if isinstance(node_362, str):
            out_362.append(node_362)
            node_362 = root_362
    return "".join(out_362)


def show_362(ch_362):
    return {"\n": "\\n", " ": "space", "\t": "\\t"}.get(ch_362, ch_362)


results_362 = []
for i_362, name_362 in enumerate(["text1.txt", "text2.txt", "text3.txt"]):
    with open(name_362) as f_362:
        text_362 = f_362.read()
    root_362, freq_362 = build_tree_362(text_362)
    codes_362 = make_codes_362(root_362)
    bits_362 = encode_362(text_362, codes_362)
    back_362 = decode_362(bits_362, root_362)

    print(f"=== {name_362} ===")
    if i_362 == 0:                                 # full table for the first file
        print(f"{'char':>6} {'freq':>5}  code")
        for ch_362, f_362 in freq_362.most_common():
            print(f"{show_362(ch_362):>6} {f_362:>5}  {codes_362[ch_362]}")
    elif len(codes_362) <= 10:
        print("Codes:", ", ".join(f"{show_362(c)}={codes_362[c]}" for c in sorted(codes_362)))
    else:
        print(f"Code table has {len(codes_362)} characters (not shown)")
    print("First 64 bits:", bits_362[:64])
    print("Decoded == original:", back_362 == text_362)
    fixed_362 = 8 * len(text_362)
    results_362.append((name_362, len(text_362), len(codes_362), fixed_362, len(bits_362)))
    print()

print("=== Compression vs 8-bit fixed-length ===")
print(f"{'file':>10} | {'chars':>6} {'distinct':>8} {'8-bit':>7} {'Huffman':>8} {'ratio':>6} {'saved':>6}")
for name_362, n_362, d_362, fixed_362, huff_362 in results_362:
    print(f"{name_362:>10} | {n_362:>6} {d_362:>8} {fixed_362:>7} {huff_362:>8} "
          f"{huff_362 / fixed_362:>6.3f} {1 - huff_362 / fixed_362:>6.1%}")
print("\nFewer distinct characters and a more uneven frequency give better compression.")
