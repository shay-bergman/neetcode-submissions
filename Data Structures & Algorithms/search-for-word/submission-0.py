class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        n, m = len(board), len(board[0])
        seen = set()

        def dfs(r, c, i):
            if i >= len(word):
                return True
            if (not (0<=r<n and 0<=c<m) or (r, c) in seen or
                board[r][c].upper() != word[i].upper()):
                return False
            
            seen.add((r, c))
            for dr, dc in directions:
                if dfs(r + dr, c + dc, i + 1):
                    return True
            seen.remove((r, c))
            return False

        for r in range(n):
            for c in range(m):
                if dfs(r, c, 0):
                    return True
        return False
        