import sys
import re
from collections import defaultdict
import math
import pprint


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

added_nodes = set()

while len(adj_list) > 1:
    corners = []
    edges = []

    for node, neighbors in adj_list.items():
        if len(neighbors) == 2:
            corners.append(node)
        elif len(neighbors) == 3:
            edges.append(node)

    cur_node = corners[0]
    if cur_node not in added_nodes:
        grid[top_row][left_col] = corners[0]
    for col in range(left_col + 1, right_col + 1):
        neighbors = adj_list[cur_node]
        if grid[top_row][col] != 0:
            cur_node = grid[top_row][col]
            neighbors = adj_list[cur_node]
            for neighbor in neighbors:
                if neighbor not in edges and neighbor not in corners and neighbor not in added_nodes:
                    grid[top_row + 1][col] = neighbor
                    added_nodes.add(neighbor)
                    
        else:
            for neighbor in neighbors:
                if col < right_col and neighbor in edges and neighbor not in added_nodes:
                    grid[top_row][col] = neighbor
                    cur_node = neighbor
                    added_nodes.add(cur_node)
                elif col == right_col and neighbor in corners and neighbor not in added_nodes:
                    grid[top_row][col] = neighbor
                    cur_node = neighbor
                    added_nodes.add(cur_node)
                elif neighbor not in edges and neighbor not in corners and neighbor not in added_nodes:
                    grid[top_row + 1][col] = neighbor
                    added_nodes.add(neighbor)
        
    for row in range(top_row + 1, bottom_row + 1):
        neighbors = adj_list[cur_node]

        if grid[row][right_col] != 0:
            cur_node = grid[row][right_col]
            neighbors = adj_list[cur_node]
            for neighbor in neighbors:
                if neighbor not in edges and neighbor not in corners and neighbor not in added_nodes:
                    grid[row][right_col - 1] = neighbor
                    added_nodes.add(neighbor)

        else:
            for neighbor in neighbors:
                if row < bottom_row and neighbor in edges and neighbor not in added_nodes:
                    grid[row][right_col] = neighbor
                    cur_node = neighbor
                    added_nodes.add(cur_node)
                elif row == bottom_row and neighbor in corners and neighbor not in added_nodes:
                    grid[row][right_col] = neighbor
                    cur_node = neighbor
                    added_nodes.add(cur_node)
                elif neighbor not in edges and neighbor not in corners and neighbor not in added_nodes:
                    grid[row][right_col - 1] = neighbor
                    added_nodes.add(neighbor)

        if top_row == 0:
            print(adj_list[375])
            print(row, cur_node)

    if top_row == 0:
        print(corners)
        print('\n'.join([' '.join([str(cell) for cell in row]) for row in grid]))

    for col in range(right_col - 1, left_col - 1, -1):
        neighbors = adj_list[cur_node]

        if grid[bottom_row][col] != 0:
            cur_node = grid[bottom_row][col]
            neighbors = adj_list[cur_node]
            for neighbor in neighbors:
                if neighbor not in edges and neighbor not in corners and neighbor not in added_nodes:
                    grid[bottom_row - 1][col] = neighbor
                    added_nodes.add(neighbor)

        for neighbor in neighbors:
            if col > left_col and neighbor in edges and neighbor not in added_nodes:
                grid[bottom_row][col] = neighbor
                cur_node = neighbor
                added_nodes.add(cur_node)
            elif col == left_col and neighbor in corners and neighbor not in added_nodes:
                grid[bottom_row][col] = neighbor
                cur_node = neighbor
                added_nodes.add(cur_node)
            elif neighbor not in edges and neighbor not in corners and neighbor not in added_nodes:
                grid[bottom_row - 1][col] = neighbor
                added_nodes.add(neighbor)

    for row in range(bottom_row - 1, top_row - 1, -1):
        neighbors = adj_list[cur_node]

        if grid[row][left_col] != 0:
            cur_node = grid[row][left_col]
            neighbors = adj_list[cur_node]
            for neighbor in neighbors:
                if neighbor not in edges and neighbor not in corners and neighbor not in added_nodes:
                    grid[row][left_col + 1] = neighbor
                    added_nodes.add(neighbor)

        for neighbor in neighbors:
            if row > top_row and neighbor in edges and neighbor not in added_nodes:
                grid[row][left_col] = neighbor
                cur_node = neighbor
                added_nodes.add(cur_node)
            elif row == 0 and neighbor in corners and neighbor not in added_nodes:
                grid[row][left_col] = neighbor
                cur_node = neighbor
                added_nodes.add(cur_node)
            elif neighbor not in edges and neighbor not in corners and neighbor not in added_nodes:
                grid[row][left_col + 1] = neighbor
                added_nodes.add(neighbor)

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

