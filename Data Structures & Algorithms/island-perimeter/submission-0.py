class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        res, n, m = 0, len(grid), len(grid[0])
        for i in range(n):
            for j in range(m):
                if grid[i][j] != 1:
                    continue
                sides = 4
                for dr, dc in directions:
                    nr, nc = dr + i, dc + j
                    if (0 <= nr < n and 0 <= nc < m and
                        grid[nr][nc] == 1):
                        sides -= 1
                res += sides
        return res 
        