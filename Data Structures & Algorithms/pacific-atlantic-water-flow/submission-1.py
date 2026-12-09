class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        n, m = len(heights), len(heights[0])
        atlSet, pacSet = set(), set()

        def dfs(r, c, seen, prev):
            if (not (0<=r<=n-1 and 0<=c<=m-1) or 
                heights[r][c] < prev or (r, c) in seen):
                return
            seen.add((r, c))
            for dr, dc in directions:
                dfs(r + dr, c + dc, seen, heights[r][c])

        for i in range(n):
           dfs(i, 0, pacSet, float('-inf'))
           dfs(i, m-1, atlSet, float('-inf'))
        for i in range(m):
           dfs(0, i, pacSet, float('-inf'))
           dfs(n-1, i, atlSet, float('-inf'))
        
        out = []
        for pos in pacSet:
            if pos in atlSet:
                out.append(list(pos))
        return out
        