import csv
from writer import write_columnar_file, STRING

with open("data/sample.csv") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

col_names = reader.fieldnames
data = {c: [] for c in col_names}

for row in rows:
    for c in col_names:
        data[c].append(row[c])

types = [STRING] * len(col_names)

write_columnar_file(
    "output.colm",
    col_names,
    [data[c] for c in col_names],
    types,
    len(rows)
)

print("CSV successfully converted to columnar format")
