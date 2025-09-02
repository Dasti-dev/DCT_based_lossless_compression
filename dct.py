# 2D DCT and IDCT implementations
import numpy as np
from scipy.fftpack import dct, idct

def level_shift(image):
    return image - 128

def fdct(block):
    block = level_shift(block)
    return np.round(dct(dct(block.T, norm='ortho').T, norm='ortho'))

def idct(block):
    block = idct(idct(block.T, norm='ortho').T, norm='ortho')
    return np.round(block + 128).astype(np.uint8)