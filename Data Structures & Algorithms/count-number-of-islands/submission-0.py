class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        islands = 0
        seen = set()

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1' and (i, j) not in seen:
                    islands += 1
                    seen.add((i, j))
                    self.cnqrIsland(i, j, grid, seen)
        return islands

    def cnqrIsland(self, i, j, grid, seen):
        
        directions = [(0, 1), (-1, 0), (1, 0), (0, -1)]
        q = deque()
        q.append((i, j))
        n, m = len(grid), len(grid[0])

        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if (nr, nc) not in seen and self.validPos(nr, nc, n, m) and grid[nr][nc] == '1':
                        seen.add((nr, nc))
                        q.append((nr, nc))




    def validPos(self, i, j, n, m):
        return (0 <= i < n) and (0 <= j < m)                    

        