class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        n, m = len(matrix), len(matrix[0])
        zeroTopRow = False
        for i in range(n):
            for j in range(m):
                if not matrix[i][j]:
                    if not i:
                        zeroTopRow = True
                    else:
                        matrix[0][j] = 0
                        matrix[i][0] = 0
        
        for i in range(1, n):
            if not matrix[i][0]:
                for j in range(m):
                    matrix[i][j] = 0

        for j in range(m):
            if not matrix[0][j]:
                for i in range(n):
                    matrix[i][j] = 0

        if zeroTopRow:
            for j in range(m):
                matrix[0][j] = 0

        