import sys
import re
from collections import defaultdict
import math
import copy

adj_list = defaultdict(list)


for line in sys.stdin:
    line = re.split('-|,', line.strip())
    line = [int(id) for id in line]
    adj_list[line[0]].extend(line[1:])
    for neighbor in line[1:]:
        adj_list[neighbor].append(line[0])

corners = []
edges = []

for node, neighbors in adj_list.items():
    if len(neighbors) == 2:
        corners.append(node)
    elif len(neighbors) == 3:
        edges.append(node)

cur_node = corners[0]
seen = set()
seen.add(cur_node)
grid = []
row = [cur_node]

grid_length = int(math.sqrt(len(adj_list)))

for i in range(1, grid_length):
    neighbors = adj_list[cur_node]
    for neighbor in neighbors:
        if neighbor not in seen and i < grid_length - 1 and neighbor in edges:
            row.append(neighbor)
            cur_node = neighbor
            seen.add(cur_node)
            break
        elif neighbor not in seen and i == grid_length - 1 and neighbor in corners:
            row.append(neighbor)
            cur_node = neighbor
            seen.add(cur_node)
            break

grid.append(row)        
cur_node = grid[0]

for n in range(1, int(math.sqrt(len(adj_list)))):
    row = []
    for cur_node in grid[-1]:
        neighbors = adj_list[cur_node]
        for neighbor in neighbors:
            if neighbor not in seen:
                row.append(neighbor)
                seen.add(neighbor)
    grid.append(row)

def find_coords(node_id):
    for i in range(0, len(grid)):
        for j in range(0, len(grid)):
            if grid[i][j] == node_id:
                return i, j

def rotate():
    new_grid = copy.deepcopy(grid)
    for i in range(0, len(grid)):
        for j in range(0, len(grid)):
            new_grid[i][j] = grid[len(grid) - j - 1][i]
    return new_grid

while True:
    node1_coords = find_coords(1)
    node2_coords = find_coords(2)
    node3_coords = find_coords(3)
    node2026_coords = find_coords(2026)

    if (47 - node1_coords[0] == 29 - node2_coords[0] == 56 - node3_coords[0]) and (30 - node1_coords[1] == 59 - node2_coords[1] == 35 - node3_coords[1]):
        break
    grid = rotate()

print(node2026_coords[0] + (47 - node1_coords[0]), node2026_coords[1] + (30 - node1_coords[1]))
