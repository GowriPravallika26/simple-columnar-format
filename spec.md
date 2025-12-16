# Simple Columnar File Format Specification

## Byte Order
Little-endian

## Header Layout
| Field | Size |
|------|------|
| Magic Number ("COLM") | 4 bytes |
| Number of Columns | 4 bytes (int32) |
| Number of Rows | 4 bytes (int32) |

For each column:
| Field | Size |
|------|------|
| Column Name Length | 4 bytes |
| Column Name | UTF-8 |
| Data Type | 1 byte (1=int32, 2=float64, 3=string) |
| Data Offset | 8 bytes |
| Compressed Size | 8 bytes |
| Uncompressed Size | 8 bytes |

## Data Section
Each column stored as a separate zlib-compressed block.

### String Encoding
Strings stored as:
- Offsets array (int32)
- Concatenated UTF-8 bytes
