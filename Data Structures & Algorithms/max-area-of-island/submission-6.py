class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        maxArea, seen = 0, set()
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        def dfs(i, j):
            if (not (0<=i<n and 0<=j<m) or
                (i, j) in seen or not grid[i][j]):
                return 0
            seen.add((i, j))
            area = 1
            for dr, dc in directions:
                nr, nc = dr + i, dc + j
                area += dfs(nr, nc)
            return area

        for i in range(n):
            for j in range(m):
                if grid[i][j] not in seen and grid[i][j] == 1:
                    maxArea = max(maxArea, dfs(i, j))
        return maxArea

        