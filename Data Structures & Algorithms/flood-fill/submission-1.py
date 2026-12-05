class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        
        directions = [(0, -1), (-1, 0), (1, 0), (0, 1)]
        neighbors = deque()
        
        def isValid(i, j):
            if not  ((0 <= i < len(image)) and (0 <= j < len(image[0]))):
                return False
            return True

        ogColor = image[sr][sc]
        if ogColor != color:
            image[sr][sc] = color
            neighbors.append((sr, sc))
        
        while neighbors:
            for _ in range(len(neighbors)):
                i, j = neighbors.popleft()
                for r, c in directions:
                    if isValid(i+r, j+c) and image[i+r][j+c] == ogColor:
                        image[i+r][j+c] = color
                        neighbors.append((i+r, j+c))
        
        return image


        
        