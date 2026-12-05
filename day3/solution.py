import sys

grid = [line for line in sys.stdin]


def find_squares(grid, top_right_i, top_right_j):
    num_squares = 0
    for j in range(top_right_j + 1, len(grid[0])):
        dist = j - top_right_j
        bottom_i = top_right_i + dist
        try:
            if (
                grid[top_right_i][j] == "#"
                and grid[bottom_i][top_right_j] == "#"
                and grid[bottom_i][j] == "#"
            ):
                num_squares += 1
        except IndexError:
            pass
    return num_squares


square_count = 0

for i, row in enumerate(grid):
    for j, cell in enumerate(row):
        if cell == "#":
            square_count += find_squares(grid, i, j)

print(square_count)
