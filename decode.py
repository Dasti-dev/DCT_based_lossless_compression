import numpy as np
from bitstream import BitStreamReader
from huffman import HuffmanDecoder, parse_huffman_tables
from zigzag import inverse_zigzag
from quantization import dequantise
from dct import idct
from markers import parse_markers
from io_utils import ycbcr_to_rgb

class JPEGDecoder:
    def __init__(self, filename):
        self.filename = filename

    def decode(self):
        markers, bitstream = parse_markers(self.filename)

        # Parse all Huffman tables
        huff_tables = {"DC": {}, "AC": {}}
        for dht_segment in markers['DHT']:
            parsed = parse_huffman_tables(dht_segment)
            huff_tables["DC"].update(parsed["DC"])
            huff_tables["AC"].update(parsed["AC"])

        huff_decoder = HuffmanDecoder(huff_tables)

        blocks = []
        reader = BitStreamReader(bitstream)
        while not reader.end_of_stream():
            block = huff_decoder.decode_block(reader, ac_table="AC", dc_table="DC")
            if block is None:
                break
            blocks.append(block)

        blocks = [inverse_zigzag(block) for block in blocks]
        blocks = [dequantise(block, markers['DQT']) for block in blocks]
        blocks = [idct(block) for block in blocks]
        blocks = [block + 128 for block in blocks]

        image_ycbcr = self._rebuild_image(blocks, markers['size'])
        Y = image_ycbcr[:, :, 0]
        Cb = image_ycbcr[:, :, 1]
        Cr = image_ycbcr[:, :, 2]
        image_rgb = ycbcr_to_rgb(Y, Cb, Cr)

        return image_rgb

    def _rebuild_image(self, blocks, size):
        h, w = size
        image = np.zeros((h, w, 3), dtype=np.uint8)
        return image
