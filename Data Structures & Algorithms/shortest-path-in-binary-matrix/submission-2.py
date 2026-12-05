class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        if grid[0][0] != 0 or grid[-1][-1] != 0:
            return -1
        if len(grid) == 1:
            return 1

        level = 1
        n = len(grid)
        q = deque()
        q.append((0, 0))
        seen = set()
        seen.add((0, 0))

        while q:
            level += 1
            for _ in range(len(q)):
                i, j = q.popleft()
                for dr in range(-1, 2):
                    for dc in range(-1, 2):
                        nr, nc = i + dr, j + dc
                        
                        if (0<=nr<n and 0<=nc<n 
                            and (nr, nc) not in seen
                            and grid[nr][nc] == 0):

                            if nr == n - 1 and nc == n - 1:
                                return level

                            seen.add((nr, nc))
                            q.append((nr, nc))
        return -1
