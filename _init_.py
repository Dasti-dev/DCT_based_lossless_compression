# __init__.py
"""
JPEG Baseline Encoder/Decoder Package

This package provides tools to encode and decode images using the
baseline JPEG compression standard.

Main exposed classes:
- JPEGEncoder: for compressing images into JPEG format
- JPEGDecoder: for decompressing JPEG files back to images
"""

# Expose only the main classes (others stay internal)
from .encode import encode
from .decode import JPEGDecoder

# Optional: define what `from jpeg import *` will bring
__all__ = ["JPEGEncoder", "JPEGDecoder"]
