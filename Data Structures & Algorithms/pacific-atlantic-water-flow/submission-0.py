class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        n, m = len(heights), len(heights[0])
        q, atlSet, pacSet = deque(), set(), set()
        for i in range(n):
           pacSet.add((i, 0))
           atlSet.add((i, m-1))
           q.append((i, 0, 'p'))
           q.append((i, m-1, 'a'))
        for i in range(m):
           pacSet.add((0, i))
           atlSet.add((n-1, i))
           q.append((0, i, 'p')) 
           q.append((n-1, i, 'a'))
        
        while q:
            r, c, ocean = q.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (not (0<=nr<=n-1 and 0<=nc<=m-1) or 
                   heights[nr][nc] < heights[r][c] or
                   ocean == 'p' and (nr, nc) in pacSet or
                   ocean == 'a' and (nr, nc) in atlSet):
                   continue
                if ocean == 'p':
                    pacSet.add((nr, nc))
                else:
                    atlSet.add((nr, nc))
                q.append((nr, nc, ocean))
        out = []
        for pos in pacSet:
            if pos in atlSet:
                out.append(list(pos))
        return out
        





        