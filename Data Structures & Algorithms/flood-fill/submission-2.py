class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        ogColor = image[sr][sc]
        if ogColor == color:
            return image
        
        n , m = len(image), len(image[0])

        def dfs(i, j):
            if min(i, j) < 0 or i >= n or j >= m or image[i][j] != ogColor:
                return image
            
            image[i][j] = color
            
            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)

            return image
        
        return dfs(sr, sc)