# markers.py
# JPEG marker writing & parsing utilities

from struct import pack, unpack

# JPEG marker constants
SOI  = b'\xFF\xD8'
EOI  = b'\xFF\xD9'
SOS  = b'\xFF\xDA'
SOF0 = b'\xFF\xC0'
DQT  = b'\xFF\xDB'
DHT  = b'\xFF\xC4'
APP0 = b'\xFF\xE0'


# ---------------------------
# WRITE MARKERS
# ---------------------------

def write_soi(f):
    f.write(SOI)


def write_app0(f):
    identifier = b'JFIF\x00'
    version = b'\x01\x01'
    units = b'\x00'
    x_density = b'\x00\x01'
    y_density = b'\x00\x01'
    x_thumbnail = b'\x00'
    y_thumbnail = b'\x00'
    payload = identifier + version + units + x_density + y_density + x_thumbnail + y_thumbnail
    length = pack(">H", len(payload) + 2)
    f.write(APP0 + length + payload)


def write_dqt(f, quality=50):
    qtable = [
        16,11,10,16,24,40,51,61,
        12,12,14,19,26,58,60,55,
        14,13,16,24,40,57,69,56,
        14,17,22,29,51,87,80,62,
        18,22,37,56,68,109,103,77,
        24,35,55,64,81,104,113,92,
        49,64,78,87,103,121,120,101,
        72,92,95,98,112,100,103,99
    ]

    scale = (quality if quality > 0 else 1)
    qtable = [max(1, min(255, (x * scale) // 50)) for x in qtable]

    payload = b'\x00' + bytes(qtable)
    length = pack(">H", len(payload) + 2)
    f.write(DQT + length + payload)


def write_sof0(f, width, height):
    precision = 8
    components = 3
    payload = pack(">BHHB", precision, height, width, components)
    payload += pack(">BBB", 1, 0x11, 0)
    payload += pack(">BBB", 2, 0x11, 0)
    payload += pack(">BBB", 3, 0x11, 0)
    length = pack(">H", len(payload) + 2)
    f.write(SOF0 + length + payload)


def write_dht(f):
    payload = b'\x00' + (b'\x00' * 16)
    payload += b'\x00'
    length = pack(">H", len(payload) + 2)
    f.write(DHT + length + payload)


def write_sos(f):
    n_components = 3
    payload = pack(">B", n_components)
    payload += pack(">BBB", 1, 0, 0)
    payload += pack(">BBB", 2, 0, 0)
    payload += pack(">BBB", 3, 0, 0)
    payload += b'\x00\x3F\x00'
    length = pack(">H", len(payload) + 2)
    f.write(SOS + length + payload)


def write_eoi(f):
    f.write(EOI)


# ---------------------------
# PARSE MARKERS
# ---------------------------

def parse_markers(filename):
    markers = {}
    bitstream = b""

    with open(filename, "rb") as f:
        data = f.read()

    if not data.startswith(SOI):
        raise ValueError("Not a valid JPEG (SOI marker missing)")

    pos = 2
    while pos < len(data):
        if data[pos] != 0xFF:
            pos += 1
            continue

        marker = data[pos:pos+2]
        pos += 2

        if marker == EOI:
            break

        elif marker == SOS:
            length = unpack(">H", data[pos:pos+2])[0]
            pos += length
            bitstream = data[pos:-2]
            break

        else:
            length = unpack(">H", data[pos:pos+2])[0]
            payload = data[pos+2:pos+length]
            pos += length

            if marker == DQT:
                markers['DQT'] = payload
            elif marker == DHT:
                if 'DHT' not in markers:
                    markers['DHT'] = []
                markers['DHT'].append(payload)
            elif marker == SOF0:
                precision = payload[0]
                height = unpack(">H", payload[1:3])[0]
                width  = unpack(">H", payload[3:5])[0]
                markers['size'] = (height, width)
            elif marker == APP0:
                markers['APP0'] = payload
            else:
                markers[marker.hex()] = payload

    return markers, bitstream
