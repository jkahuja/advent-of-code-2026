import sys

from collections import defaultdict

id_count = defaultdict(int)

freq1 = 0
freq2 = 0
freq3 = 0

for line in sys.stdin:
    id_count[int(line)] += 1

id_count_list = [(id_val, count) for (id_val, count) in id_count.items()]
print(id_count_list)

sorted_id_count_list = sorted(id_count_list, key=lambda x: x[1])

print(
    sorted_id_count_list[-1][0]
    * sorted_id_count_list[-2][0]
    * sorted_id_count_list[-3][0]
)
