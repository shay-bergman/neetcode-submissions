class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        delTopRow = delLeftCol = False
        n, m = len(matrix), len(matrix[0])
        for i in range(n):
            for j in range(m):
                if i == 0 and matrix[i][j] == 0:
                    delTopRow = True
                if j == 0 and matrix[i][j] == 0:
                    delLeftCol = True
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0
        
        for i in range(1, n):
            if not matrix[i][0]:
                for j in range(m):
                    matrix[i][j] = 0
        
        for j in range(1, m):
            if not matrix[0][j]:
                for i in range(n):
                    matrix[i][j] = 0
        
        if delTopRow:
            for j in range(m):
                    matrix[0][j] = 0
        
        if delLeftCol:
            for i in range(n):
                    matrix[i][0] = 0
