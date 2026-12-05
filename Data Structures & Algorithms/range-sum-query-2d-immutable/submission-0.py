class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        n, m = len(matrix), len(matrix[0])
        self.prefixMatrix = [[0] * (m+1) for _ in range(n+1)]
        for i in range(n):
            prefix = 0
            for j in range(m):
                prefix += matrix[i][j]
                self.prefixMatrix[i+1][j+1] = prefix

        for j in range(1, m+1):
            for i in range(2, n+1):
                self.prefixMatrix[i][j] += self.prefixMatrix[i-1][j]

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        bigSqr = self.prefixMatrix[row2+1][col2+1]
        upSqr = self.prefixMatrix[row1][col2+1]
        leftSqr = self.prefixMatrix[row2+1][col1]
        upLeftSqr = self.prefixMatrix[row1][col1]
        
        return bigSqr - upSqr - leftSqr + upLeftSqr
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)