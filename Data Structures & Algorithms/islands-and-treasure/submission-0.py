class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647 
        n, m = len(grid), len(grid[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        q = deque()
        
        for i in range(n):
            for j in range(m):
                if not grid[i][j]:
                    q.append((i, j))

        dist = 0
        while q:
            for _ in range(len(q)):
                prevR, prevC = q.popleft()
                for dR, dC in directions:
                    currR, currC = prevR + dR, prevC + dC
                    if (not (0<=currR<n and 0<=currC<m) or
                        grid[currR][currC] < INF):
                        continue
                    grid[currR][currC] = 1 + dist
                    q.append((currR, currC))
            dist += 1

            
                    
        