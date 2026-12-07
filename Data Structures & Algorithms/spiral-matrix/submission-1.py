class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        out = []
        topLeft, botRight = [0,0], [len(matrix)-1, len(matrix[0])-1]
        while topLeft[0] <= botRight[0] and topLeft[1] <= botRight[1]:
            # top row
            for i in range(topLeft[1], botRight[1] + 1):
                out.append(matrix[topLeft[0]][i])
            # left col
            for i in range(topLeft[0] + 1, botRight[0] + 1):
                out.append(matrix[i][botRight[1]])
            # bot row
            if topLeft[0] == botRight[0]: # in case of 1 inner last row
                return out
            for i in range(botRight[1] - 1, topLeft[1] - 1, -1):
                out.append(matrix[botRight[0]][i])
            # right col
            if topLeft[1] == botRight[1]: # in case of 1 inner last col
                return out
            for i in range(botRight[0] - 1, topLeft[0], -1):
                out.append(matrix[i][topLeft[1]])
            # inc
            topLeft = [topLeft[0] + 1, topLeft[1] + 1]
            botRight = [botRight[0] - 1, botRight[1] - 1]
        
        return out