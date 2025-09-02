# huffman.py
import heapq
from collections import Counter, namedtuple

class Node(namedtuple("Node", ["symbol", "freq", "left", "right"])):
    def __lt__(self, other):
        return self.freq < other.freq

def build_huffman_tree(data):
    freq = Counter(data)
    heap = [Node(sym, f, None, None) for sym, f in freq.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        parent = Node(None, left.freq + right.freq, left, right)
        heapq.heappush(heap, parent)
    return heap[0]

def generate_codes(node, prefix="", codebook=None):
    if codebook is None:
        codebook = {}
    if node.symbol is not None:
        codebook[node.symbol] = prefix
    else:
        generate_codes(node.left, prefix + "0", codebook)
        generate_codes(node.right, prefix + "1", codebook)
    return codebook

def huffman_encode(data):
    if len(data) == 0:
        return ""
    tree = build_huffman_tree(data)
    codes = generate_codes(tree)
    encoded_bits = "".join(codes[symbol] for symbol in data)
    return encoded_bits


# --------------------------
# JPEG Huffman Decoder
# --------------------------
class HuffmanDecoder:
    def __init__(self, huff_tables):
        self.lookup = {}
        for table_class, table in huff_tables.items():
            inv_table = {v: k for k, v in table.items()}
            self.lookup[table_class] = inv_table

    def decode_symbol(self, reader, table_class="DC"):
        code = ""
        while True:
            bit = reader.read_bit()
            if bit is None:
                return None
            code += str(bit)
            if code in self.lookup[table_class]:
                return self.lookup[table_class][code]

    def decode_block(self, reader, ac_table="AC", dc_table="DC"):
        block = []
        dc_symbol = self.decode_symbol(reader, dc_table)
        if dc_symbol is None:
            return None
        block.append(dc_symbol)
        while len(block) < 64:
            symbol = self.decode_symbol(reader, ac_table)
            if symbol is None:
                return None
            if symbol == 0:
                while len(block) < 64:
                    block.append(0)
                break
            block.append(symbol)
        return block


def parse_huffman_tables(raw_bytes):
    """
    Parse one DHT segment (without marker, with length stripped).
    Returns: {'DC': {...}, 'AC': {...}}
    """
    tables = {"DC": {}, "AC": {}}
    i = 0

    while i < len(raw_bytes):
        table_info = raw_bytes[i]
        table_class = "DC" if (table_info >> 4) == 0 else "AC"
        i += 1

        # Be tolerant of truncated/empty DHT payloads
        if i + 16 > len(raw_bytes):
            # Return what we have so far rather than failing hard
            return tables
        code_lengths = raw_bytes[i:i+16]
        i += 16
        total_symbols = sum(code_lengths)

        if i + total_symbols > len(raw_bytes):
            # Return partial tables if symbols are truncated
            return tables
        symbols = raw_bytes[i:i+total_symbols]
        i += total_symbols

        code = 0
        idx = 0
        for bit_len in range(1, 17):
            for _ in range(code_lengths[bit_len - 1]):
                binary_code = format(code, f'0{bit_len}b')
                tables[table_class][symbols[idx]] = binary_code
                code += 1
                idx += 1
            code <<= 1

    return tables
