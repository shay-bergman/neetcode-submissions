class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxIslands = 0
        seen = set()

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1 and (i, j) not in seen:
                    seen.add((i, j))
                    maxIslands = max(maxIslands, self.cnqrIsland(i, j, grid, seen))
        return maxIslands

    def cnqrIsland(self, i, j, grid, seen):
        size = 1
        directions = [(0, 1), (-1, 0), (1, 0), (0, -1)]
        q = deque()
        q.append((i, j))
        n, m = len(grid), len(grid[0])

        while q:
            r, c = q.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (self.validPos(nr, nc, n, m)
                   and grid[nr][nc] == 1
                   and (nr, nc) not in seen):
                    size += 1
                    seen.add((nr, nc))
                    q.append((nr, nc))
        return size

    def validPos(self, i, j, n, m):
        return (0 <= i < n) and (0 <= j < m)    