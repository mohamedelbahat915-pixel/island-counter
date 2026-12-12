import numpy as np
from collections import deque


def count_islands_dfs(grid):
    if not grid or not grid[0]:
        return 0

    rows = len(grid)
    cols = len(grid[0])
    visited = set()
    islands = 0

    def dfs(r, c):
        stack = [(r, c)]

        while stack:
            x, y = stack.pop()

            if (
                x < 0 or x >= rows or
                y < 0 or y >= cols or
                grid[x][y] != 1 or
                (x, y) in visited
            ):
                continue

            visited.add((x, y))

            stack.append((x + 1, y))
            stack.append((x - 1, y))
            stack.append((x, y + 1))
            stack.append((x, y - 1))

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and (r, c) not in visited:
                dfs(r, c)
                islands += 1

    return islands


def count_islands_bfs(grid):
    if not grid or not grid[0]:
        return 0

    rows = len(grid)
    cols = len(grid[0])
    visited = set()
    islands = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and (r, c) not in visited:
                queue = deque([(r, c)])
                visited.add((r, c))

                while queue:
                    x, y = queue.popleft()

                    for dx, dy in [
                        (1, 0), (-1, 0),
                        (0, 1), (0, -1)
                    ]:
                        nx = x + dx
                        ny = y + dy

                        if (
                            0 <= nx < rows and
                            0 <= ny < cols and
                            grid[nx][ny] == 1 and
                            (nx, ny) not in visited
                        ):
                            visited.add((nx, ny))
                            queue.append((nx, ny))

                islands += 1

    return islands


grid = np.array([
    [1, 1, 0, 0, 0],
    [1, 1, 0, 1, 1],
    [0, 0, 0, 1, 0],
    [1, 0, 0, 0, 0],
    [1, 1, 0, 1, 1]
]).tolist()

print("Grid:")
for row in grid:
    print(row)

print("DFS Islands:", count_islands_dfs(grid))
print("BFS Islands:", count_islands_bfs(grid))
