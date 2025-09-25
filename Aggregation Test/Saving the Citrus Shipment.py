from collections import deque

def orangesRotting(grid):
    fresh = 0
    q = deque()
    m = len(grid)
    n = len(grid[0])

    for i in range(m):
        for j in range(n):
            if grid[i][j] == 1:
                fresh += 1
            if grid[i][j] == 2:
                q.append((i, j, 0))

    minute = 0
    while q:
        i, j, minute = q.popleft()
        for r, c in [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]:
            if 0 <= r < m and 0 <= c < n and grid[r][c] == 1:
                grid[r][c] = 2
                fresh -= 1
                q.append((r, c, minute + 1))

    if fresh > 0:
        return -1
    else:
        return minute

rows, cols = map(int, input().split())
grid = [[int(x) for x in input().split()] for i in range(rows)]

print(orangesRotting(grid))
