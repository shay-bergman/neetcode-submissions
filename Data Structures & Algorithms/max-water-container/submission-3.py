class Solution:
    def maxArea(self, heights: List[int]) -> int:
        L = maxArea = 0
        R = len(heights) - 1

        while L < R:
            currArea = (R - L) * min(heights[L], heights[R])
            maxArea = max(maxArea, currArea)
            if heights[L] > heights[R]:
                R -= 1
            else:
                L += 1
        return maxArea
        