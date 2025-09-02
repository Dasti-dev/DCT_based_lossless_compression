# Entry point

from encode import encode
from decode import JPEGDecoder
from io_utils import load_image, save_image

# Load image
img = load_image("input.png")

# Encode -> compressed.jpg
encode("input.png", "compressed.jpg", quality=50)

# Decode from compressed.jpg
decoder = JPEGDecoder("compressed.jpg")
reconstructed = decoder.decode()

# Save output
save_image("output.jpg", reconstructed)
