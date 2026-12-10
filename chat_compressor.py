import heapq
from collections import Counter


class Node:
    def __init__(self, freq, char=None, left=None, right=None):
        self.freq = freq
        self.char = char
        self.left = left
        self.right = right


def build_tree(text):
    freq = Counter(text)
 
    heap = [(f, i, Node(f, ch)) for i, (ch, f) in enumerate(freq.items())]
    heapq.heapify(heap)
    i = len(heap)

    while len(heap) > 1:
        f1, _, a = heapq.heappop(heap)   # rarest
        f2, _, b = heapq.heappop(heap)   # second rarest
        heapq.heappush(heap, (f1 + f2, i, Node(f1 + f2, None, a, b)))
        i += 1
    return heap[0][2], freq


def build_codes(node, prefix="", codes=None):
    if codes is None:
        codes = {}
    if node.char is not None:                 
        codes[node.char] = prefix or "0"    
        return codes
    build_codes(node.left, prefix + "0", codes)   
    build_codes(node.right, prefix + "1", codes)  
    return codes


def encode(text, codes):
    return "".join(codes[ch] for ch in text)


def decode(bits, root):
    if root.char is not None:              
        return root.char * len(bits)
    out, node = [], root
    for b in bits:
        node = node.left if b == "0" else node.right
        if node.char is not None:
            out.append(node.char)
            node = root
    return "".join(out)


def show(text):
    root, freq = build_tree(text)
    codes = build_codes(root)
    bits = encode(text, codes)

    original_bits = len(text.encode("utf-8")) * 8
    huffman_bits = len(bits)
    saved = (1 - huffman_bits / original_bits) * 100

    print(f"\n{'Char':<8}{'Freq':>6}{'Code':>14}{'Bits':>7}")
    print("-" * 35)
    for ch, code in sorted(codes.items(), key=lambda x: (len(x[1]), x[0])):
        label = repr(ch) if ch.isspace() else ch
        print(f"{label:<8}{freq[ch]:>6}{code:>14}{freq[ch] * len(code):>7}")
    print("-" * 35)

    print(f"\nOriginal (UTF-8):  {original_bits} bits")
    print(f"Huffman:           {huffman_bits} bits")
    print(f"Saved:             {saved:.1f}%")

    ok = decode(bits, root) == text
    print(f"Decode check:      {'OK - text restored exactly' if ok else 'FAILED'}\n")


if __name__ == "__main__":
    print("1) Example message")
    print("2) Type my own message")
    choice = input("Choose: ").strip()

    if choice == "2":
        msg = input("Message: ")
    else:
        msg = "hello hello hello, how are you? hello!"

    if msg:
        show(msg)
    else:
        print("Empty message.")