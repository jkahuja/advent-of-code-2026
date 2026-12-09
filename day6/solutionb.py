import sys
import re
from collections import defaultdict
import math

adj_list = defaultdict(list)


for line in sys.stdin:
    line = re.split('-|,', line.strip())
    line = [int(id) for id in line]
    adj_list[line[0]].extend(line[1:])
    for neighbor in line[1:]:
        adj_list[neighbor].append(line[0])

grid = [[0 for _ in range(int(math.sqrt(len(adj_list))))] for _ in range(int(math.sqrt(len(adj_list))))]

top_row = 0
bottom_row = len(grid) - 1

left_col = 0
right_col = len(grid) - 1

HORIZ = 1
VERT = 2

seen = set()

# TODO: test this with basic case to see if it prints out correct grid, then refine this function and ensure it continues printing out correct grid on small input

def traverse_row_or_col(direction, lower_bound, upper_bound, constant_ind, cur_node):
    # NOTE: calculate step function - it's negative when lower bound is greater than upper bound
    step = 1 if lower_bound < upper_bound else -1
    for n in range(lower_bound, upper_bound, step):
        neighbors = adj_list[cur_node]
        for neighbor in neighbors:
            at_edge = (n < upper_bound - 1) if step == 1 else (n > upper_bound +  1)
            if at_edge and neighbor in edges and neighbor not in seen:
                cur_node = neighbor
                seen.add(cur_node)
                if direction == HORIZ:
                    grid[constant_ind][n] = cur_node
                else:
                    grid[n][constant_ind] = cur_node
                break
            elif not at_edge and neighbor in corners and neighbor not in seen:
                cur_node = neighbor
                seen.add(cur_node)
                if direction == HORIZ:
                    grid[constant_ind][n] = cur_node
                else:
                    grid[n][constant_ind] = cur_node
                break
            elif neighbor not in edges and neighbor not in corners and neighbor not in seen:
                if direction == HORIZ and step == 1:
                    grid[constant_ind + 1][n] = neighbor
                elif direction == HORIZ and step == -1:
                    grid[constant_ind - 1][n] = neighbor
                elif direction == VERT and step == 1:
                    grid[n][constant_ind - 1] = neighbor
                elif direction == VERT and step == -1:
                    grid[n][constant_ind + 1] = neighbor
                seen.add(neighbor)

    return cur_node


    

while len(adj_list) > 1:
    corners = []
    edges = []

    for node, neighbors in adj_list.items():
        if len(neighbors) == 2:
            corners.append(node)
        elif len(neighbors) == 3:
            edges.append(node)

    cur_node = corners[0]
    if cur_node not in seen:
        grid[top_row][left_col] = corners[0]
        seen.add(cur_node)

    cur_node = traverse_row_or_col(HORIZ, left_col + 1, right_col + 1, top_row, cur_node)

    cur_node = traverse_row_or_col(VERT, top_row + 1, bottom_row + 1, right_col, cur_node)

    cur_node = traverse_row_or_col(HORIZ, right_col - 1, left_col - 1, bottom_row, cur_node)

    cur_node = traverse_row_or_col(VERT, bottom_row - 1, top_row - 1, left_col, cur_node)
    print('\n'.join([' '.join([str(cell) for cell in row]) for row in grid]))

    nodes_to_remove = []
    for node, neighbors in adj_list.items():
        if len(neighbors) < 4:
            nodes_to_remove.append(node)
    for node in nodes_to_remove:
        neighbors = adj_list[node]
        for neighbor in neighbors:
            adj_list[neighbor].remove(node)
        del adj_list[node]

    top_row += 1
    bottom_row -= 1
    left_col += 1
    right_col -= 1

#print('\n'.join([' '.join([str(cell) for cell in row]) for row in grid]))

"""
# find id 1 and  id 2026
for i, row in enumerate(grid):
    for j, cell in enumerate(grid[i]):
       if cell == 1:
            cell1_i = i
            cell1_j = j
            print("cell 1 i, j = ", cell1_i, cell1_j)
       if cell == 2:
            cell2_i = i
            cell2_j = j
            print("cell 2 i, j = ", cell2_i, cell2_j)
       if cell == 3:
            cell3_i = i
            cell3_j = j
            print("cell 3 i, j = ", cell3_i, cell3_j)
       if cell == 2026:
            cell2026_i = i
            cell2026_j = j
            print("cell 2026 i, j = ", cell2026_i, cell2026_j)

print("CELL 2026 coords")
print(47 + (cell1_i - cell2026_i), 30 + (cell1_j - cell2026_j))

print("CELL 2 coords, expecting 29, 59")
print(47 + (cell1_i - cell2_i), 30 + (cell1_j - cell2_j))

print("CELL 3 coords, expecting 56, 35")
print(47 + (cell1_i - cell3_i), 30 + (cell1_j - cell3_j))

"""
