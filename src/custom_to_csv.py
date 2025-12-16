import csv
import struct
from reader import read_columns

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

# Read columnar file
data = read_columns("output.colm")

# IMPORTANT: number of rows (same as sample.csv)
rows = 2

decoded = {}
for col, raw in data.items():
    decoded[col] = decode_string_column(raw, rows)

# Write CSV
with open("output.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(decoded.keys())
    for i in range(rows):
        writer.writerow([decoded[c][i] for c in decoded])

print("Custom format successfully converted back to CSV")
print("Check output.csv file")
