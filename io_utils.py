# io_utils.py

from PIL import Image
import numpy as np

def load_image(path):
    img = Image.open(path).convert('RGB')
    return np.array(img, dtype=np.uint8)

def rgb_to_ycbcr(img):
    R, G, B = img[:,:,0], img[:,:,1], img[:,:,2]
    Y  =  0.299*R + 0.587*G + 0.114*B
    Cb = -0.168736*R - 0.331264*G + 0.5*B + 128
    Cr =  0.5*R - 0.418688*G - 0.081312*B + 128
    return [Y.astype(np.uint8), Cb.astype(np.uint8), Cr.astype(np.uint8)]

def ycbcr_to_rgb(Y, Cb, Cr):
    Y  = Y.astype(np.float32)
    Cb = Cb.astype(np.float32) - 128
    Cr = Cr.astype(np.float32) - 128

    R = Y + 1.402 * Cr
    G = Y - 0.344136 * Cb - 0.714136 * Cr
    B = Y + 1.772 * Cb

    # Clip values to [0, 255] and convert back to uint8
    R = np.clip(R, 0, 255).astype(np.uint8)
    G = np.clip(G, 0, 255).astype(np.uint8)
    B = np.clip(B, 0, 255).astype(np.uint8)

    return np.stack([R, G, B], axis=2)

def save_image(path, img_array):
    img = Image.fromarray(img_array, 'RGB')
    img.save(path)
