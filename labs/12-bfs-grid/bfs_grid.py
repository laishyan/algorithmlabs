"""Find the fewest steps from top left to bottom right. A 1 is a wall."""

from collections import deque


def shortest_path(grid: list[list[int]]) -> int:
    if not grid or not grid[0] or grid[0][0] == 1:
        return -1

    rows = len(grid)
    columns = len(grid[0])
    queue = deque([(0, 0, 0)])  # row, column, steps
    visited = {(0, 0)}
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while queue:
        row, column, steps = queue.popleft()
        if row == rows - 1 and column == columns - 1:
            return steps

        for dr, dc in directions:
            r = row + dr
            c = column + dc
            if 0 <= r < rows and 0 <= c < columns:
                if grid[r][c] == 0 and (r, c) not in visited:
                    visited.add((r, c))
                    queue.append((r, c, steps + 1))

    return -1  # No path exists.


if __name__ == "__main__":
    grid = [
        [0, 1, 0],
        [0, 0, 0],
        [1, 1, 0],
    ]
    print(shortest_path(grid))  # 4
