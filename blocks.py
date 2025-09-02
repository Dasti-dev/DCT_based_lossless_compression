# blocks.py
import numpy as np

def pad_image(channel, block_size=8):
    h, w = channel.shape
    pad_h = (block_size - h % block_size) % block_size
    pad_w = (block_size - w % block_size) % block_size
    padded = np.pad(channel, ((0, pad_h), (0, pad_w)), mode='edge')
    return padded

def split_into_blocks(channel, block_size=8):
    channel = pad_image(channel, block_size)
    h, w = channel.shape
    blocks = []
    for i in range(0, h, block_size):
        for j in range(0, w, block_size):
            block = channel[i:i+block_size, j:j+block_size]
            blocks.append(block)
    return np.array(blocks)

def merge_blocks(blocks, h, w, block_size=8):
    out = np.zeros((h, w), dtype=blocks.dtype)
    idx = 0
    for i in range(0, h, block_size):
        for j in range(0, w, block_size):
            out[i:i+block_size, j:j+block_size] = blocks[idx]
            idx += 1
    return out
