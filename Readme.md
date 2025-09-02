# DCT Lossless Image Compression

This project implements a **lossless JPEG-like image compression and decompression system** using **Discrete Cosine Transform (DCT)**, **quantization**, **zigzag scanning**, and **Huffman coding/decoding**. It allows compressing images into a custom format and reconstructing them back with minimal data loss.

---

## Features

- **DCT-based compression:** Converts 8x8 image blocks to frequency domain.
- **Quantization & Dequantization:** Reduces redundancy while allowing reconstruction.
- **Zigzag Scan:** Orders DCT coefficients for efficient entropy coding.
- **Huffman Encoding & Decoding:** Efficient lossless coding for DC and AC coefficients.
- **JPEG Marker Handling:** Implements SOI, EOI, DQT, DHT, SOS, and SOF0 markers.
- **YCbCr to RGB conversion:** Supports color images.

---

## Project Structure

DCT_lossless_image_compression/
├── main.py # Entry point: compress and decompress images
├── dct.py # DCT and inverse DCT functions
├── quantization.py # Quantization and dequantization logic
├── zigzag.py # Zigzag and inverse zigzag scans
├── huffman.py # Huffman encoder and decoder
├── markers.py # JPEG marker read/write utilities
├── decode.py # JPEG decoder
├── encode.py # JPEG encoder
├── io_utils.py # Image read/write and YCbCr-RGB conversion
├── README.md # Project documentation
└── requirements.txt # Python dependencies

## Run
add input.png 
python main.py
