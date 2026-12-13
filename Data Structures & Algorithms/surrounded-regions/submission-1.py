class Solution:
    def solve(self, board: List[List[str]]) -> None:
        n, m = len(board), len(board[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        free = set()
        Os = set()

        def dfs(i, j):
            if (not (0<=i<n and 0<=j<m) or
                board[i][j] == 'X' 
                or (i, j) in free):
                return
            free.add((i, j))
            for dr, dc in directions:
                nr, nc = i + dr, j + dc
                dfs(nr, nc)

        for i in range(n):
            for j in range(m):
                if board[i][j] == 'O':
                    Os.add((i, j))
                    if i in [0, n - 1] or j in [0, m - 1]:
                        dfs(i, j)
        
        for r, c in Os:
            if not (r, c) in free:
                board[r][c] = 'X'

        