class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water, head, tail = 0, 0, len(heights)-1
        while head < tail:
            cur_water = (tail - head) * min(heights[head], heights[tail])
            max_water = max(max_water, cur_water)
            if heights[head] < heights[tail]:
                head += 1
            else:
                tail -= 1
        return max_water