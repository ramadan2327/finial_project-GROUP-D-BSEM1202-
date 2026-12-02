import heapq


class Node:
    """One node of the Huffman tree."""

    def __init__(self, freq, label, symbol=None, left=None, right=None):
        self.freq = freq
        self.label = label      # symbols covered by this node, for printing
        self.symbol = symbol    # only leaves have a symbol
        self.left = left
        self.right = right


def build_huffman(freqs):
    """Build the Huffman tree and print every merge step."""
    heap = []
    order = 0   # tie-breaker: keeps the order stable when frequencies are equal

    for symbol, freq in freqs.items():
        heapq.heappush(heap, (freq, order, Node(freq, symbol, symbol)))
        order += 1

    step = 1
    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)    # smallest
        f2, _, right = heapq.heappop(heap)   # second smallest
        parent = Node(f1 + f2, left.label + right.label, None, left, right)
        print(f"Step {step}: merge {left.label} ({f1}) + {right.label} ({f2}) = {f1 + f2}")
        heapq.heappush(heap, (f1 + f2, order, parent))
        order += 1
        step += 1

    return heap[0][2]


def get_codes(node, code, codes):
    """Walk the tree: left adds '0', right adds '1'."""
    if node.symbol is not None:     # a leaf: save its code
        codes[node.symbol] = code
        return
    get_codes(node.left, code + "0", codes)
    get_codes(node.right, code + "1", codes)


# ---------- RUN THE PROGRAM ----------
freqs = {"a": 2, "b": 4, "c": 8, "d": 16, "e": 16}

root = build_huffman(freqs)

codes = {}
get_codes(root, "", codes)

print()
print("Symbol  Frequency  Code  Bits  Frequency x Bits")
total_bits = 0
for symbol in freqs:
    bits = len(codes[symbol])
    total_bits += freqs[symbol] * bits
    print(f"{symbol:<7} {freqs[symbol]:<10} {codes[symbol]:<5} {bits:<5} {freqs[symbol] * bits}")

print()
print("Total encoded length:", total_bits, "bits")
print("Fixed 3-bit length:  ", sum(freqs.values()) * 3, "bits")