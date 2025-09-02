# bitstream.py
# Bit stream writer/reader with JPEG 0xFF stuffing

class BitStreamWriter:
    def __init__(self):
        self.buffer = 0
        self.nbits = 0
        self.bytes = []

    def write(self, bitstring):
        """Write a string of '0' and '1' bits into the stream."""
        for b in bitstring:
            bit = 1 if b == '1' else 0
            self.buffer = (self.buffer << 1) | bit
            self.nbits += 1
            if self.nbits == 8:
                self._flush_byte()

    def _flush_byte(self):
        byte = self.buffer & 0xFF
        self.bytes.append(byte)
        if byte == 0xFF:  # JPEG rule: stuff a zero
            self.bytes.append(0x00)
        self.buffer = 0
        self.nbits = 0

    def flush(self, f):
        """Flush remaining bits and write to file."""
        if self.nbits > 0:
            self.buffer <<= (8 - self.nbits)
            self._flush_byte()
        f.write(bytes(self.bytes))


class BitStreamReader:
    def __init__(self, data):
        self.data = data
        self.pos = 0
        self.buffer = 0
        self.nbits = 0

    def end_of_stream(self):
        return self.pos >= len(self.data) and self.nbits == 0

    def read_bit(self):
        if self.nbits == 0:
            if self.pos >= len(self.data):
                return None
            self.buffer = self.data[self.pos]
            self.pos += 1
            if self.buffer == 0xFF:
                # skip stuffed zero if present
                if self.pos < len(self.data) and self.data[self.pos] == 0x00:
                    self.pos += 1
            self.nbits = 8
        bit = (self.buffer >> (self.nbits - 1)) & 1
        self.nbits -= 1
        return bit
