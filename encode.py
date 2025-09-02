# encode.py
from io_utils import load_image
from blocks import split_into_blocks
from dct import fdct
from quantization import quantise
from zigzag import zigzag
from huffman import huffman_encode
from bitstream import BitStreamWriter
import markers
import numpy as np

def rgb_to_ycbcr(img):
    """Convert RGB image to YCbCr"""
    # img assumed as numpy array shape (H, W, 3)
    xform = np.array([[ 0.299,     0.587,     0.114],
                      [-0.168736, -0.331264,  0.5  ],
                      [ 0.5,      -0.418688, -0.081312]])
    ycbcr = img @ xform.T
    ycbcr[:,:,1:] += 128.0
    return ycbcr

def encode(input_file, output_file, quality=50):
    # 1. Load image & convert to YCbCr
    img = load_image(input_file)    # shape (H, W, 3), dtype uint8
    img = rgb_to_ycbcr(img).astype(np.float32)

    Y, Cb, Cr = img[:,:,0], img[:,:,1], img[:,:,2]

    # 2. Split each channel into 8x8 blocks
    y_blocks = split_into_blocks(Y)
    cb_blocks = split_into_blocks(Cb)
    cr_blocks = split_into_blocks(Cr)

    # 3. Open output file
    with open(output_file, "wb") as f:
        markers.write_soi(f)
        markers.write_app0(f)
        markers.write_dqt(f, quality)
        markers.write_sof0(f, img.shape[1], img.shape[0])  # width, height
        markers.write_dht(f)
        markers.write_sos(f)

        # 4. Process each block
        bitstream = BitStreamWriter()
        for block in list(y_blocks) + list(cb_blocks) + list(cr_blocks):
            coeffs = fdct(block)
            qcoeffs = quantise(coeffs, quality)
            zz = zigzag(qcoeffs)
            huff = huffman_encode(zz)
            bitstream.write(huff)

        # 5. Flush & End of Image
        bitstream.flush(f)
        markers.write_eoi(f)
