import struct
import zlib

INT = 1
FLOAT = 2
STRING = 3

def write_columnar_file(filename, col_names, columns, types, rows):
    with open(filename, "wb") as f:
        # Magic + metadata
        f.write(b"COLM")
        f.write(struct.pack("<i", len(col_names)))
        f.write(struct.pack("<i", rows))

        # Reserve header space
        header_pos = f.tell()
        f.write(b"\x00" * (len(col_names) * 50))

        metadata = []

        # Write column blocks
        for col, dtype in zip(columns, types):
            start = f.tell()

            if dtype == INT:
                raw = b"".join(struct.pack("<i", int(v)) for v in col)
            elif dtype == FLOAT:
                raw = b"".join(struct.pack("<d", float(v)) for v in col)
            else:
                encoded = [v.encode("utf-8") for v in col]
                offsets = []
                pos = 0
                for s in encoded:
                    pos += len(s)
                    offsets.append(pos)

                raw = (
                    b"".join(struct.pack("<i", o) for o in offsets)
                    + b"".join(encoded)
                )

            compressed = zlib.compress(raw)
            f.write(compressed)

            metadata.append((start, len(compressed), len(raw)))

        # Write header
        f.seek(header_pos)
        for name, dtype, meta in zip(col_names, types, metadata):
            f.write(struct.pack("<i", len(name)))
            f.write(name.encode("utf-8"))
            f.write(struct.pack("<b", dtype))
            f.write(struct.pack("<qqq", *meta))
