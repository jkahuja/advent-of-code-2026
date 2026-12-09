import sys
import itertools

num_instructions = 0

barcode = ""

for line in sys.stdin:
    barcode += line.strip()

cur_pattern = ""

print(barcode)
    
