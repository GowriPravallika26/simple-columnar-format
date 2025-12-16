import struct
import zlib

def read_columns(filename, required_cols=None):
    with open(filename, "rb") as f:
        assert f.read(4) == b"COLM"

        num_cols = struct.unpack("<i", f.read(4))[0]
        rows = struct.unpack("<i", f.read(4))[0]

        schema = []
        for _ in range(num_cols):
            name_len = struct.unpack("<i", f.read(4))[0]
            name = f.read(name_len).decode("utf-8")
            dtype = struct.unpack("<b", f.read(1))[0]
            offset, comp, uncomp = struct.unpack("<qqq", f.read(24))
            schema.append((name, dtype, offset, comp, uncomp))

        result = {}

        for name, dtype, offset, comp, uncomp in schema:
            if required_cols and name not in required_cols:
                continue

            f.seek(offset)
            compressed = f.read(comp)
            data = zlib.decompress(compressed)
            result[name] = data

        return result
def decode_string_column(raw, rows):
    offsets = []
    for i in range(rows):
        offsets.append(struct.unpack("<i", raw[i*4:(i+1)*4])[0])

    strings = []
    start = rows * 4
    prev = 0

    for off in offsets:
        strings.append(raw[start + prev:start + off].decode("utf-8"))
        prev = off

    return strings
