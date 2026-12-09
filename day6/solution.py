import sys
import re
from collections import defaultdict

adj_list = defaultdict(list)

for line in sys.stdin:
    line = re.split('-|,', line.strip())
    line = [int(id) for id in line]
    adj_list[line[0]].extend(line[1:])
    for neighbor in line[1:]:
        adj_list[neighbor].append(line[0])

while len(adj_list) > 1:
    nodes_to_remove = []
    for node, neighbors in adj_list.items():
        if len(neighbors) < 4:
            nodes_to_remove.append(node)
    for node in nodes_to_remove:
        neighbors = adj_list[node]
        for neighbor in neighbors:
            adj_list[neighbor].remove(node)
        del adj_list[node]

print(list(adj_list.keys())[0])
