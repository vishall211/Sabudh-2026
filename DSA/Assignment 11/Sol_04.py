from collections import deque


def pacific_atlantic(heights):
    m, n = len(heights), len(heights[0])

    def bfs(cells):
        visited = set(cells)
        queue = deque(cells)

        while queue:
            r, c = queue.popleft()

            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r + dr, c + dc

                if 0 <= nr < m and 0 <= nc < n:
                    if (nr, nc) not in visited and heights[nr][nc] >= heights[r][c]:
                        visited.add((nr, nc))
                        queue.append((nr, nc))

        return visited

    # Start from the boundaries of both oceans
    pacific = [(i, 0) for i in range(m)] + [(0, j) for j in range(n)]
    atlantic = [(i, n - 1) for i in range(m)] + [(m - 1, j) for j in range(n)]

    pacific_cells = bfs(pacific)
    atlantic_cells = bfs(atlantic)

    # Find cells that can reach both oceans
    return [list(cell) for cell in sorted(pacific_cells & atlantic_cells)]


heights = [
    [1, 2, 2, 3, 5],
    [3, 2, 3, 4, 4],
    [2, 4, 5, 3, 1],
    [6, 7, 1, 4, 5],
    [5, 1, 1, 2, 4]
]

print("\n",pacific_atlantic(heights))
print("\n")