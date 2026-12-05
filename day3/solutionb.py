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
    for i in range(top_right_i + 1, len(grid)):
        for j in range(top_right_j + 1, len(grid[i])):
            dist_rows = i - top_right_i
            dist_cols = j - top_right_j
            another_i = top_right_i + dist_cols
            another_j = top_right_j - dist_rows
            last_i = i + dist_cols
            last_j = j - dist_rows
            if another_j < 0 or last_j < 0:
                continue
            try:
                if (
                    grid[i][j] == "#"
                    and grid[another_i][another_j] == "#"
                    and grid[last_i][last_j] == "#"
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
