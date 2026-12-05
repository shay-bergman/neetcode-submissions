class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)
        while len(stones) > 1:
            x = heapq.heappop(stones) * -1
            y = heapq.heappop(stones) * -1
            if x < y:
                heapq.heappush(stones, -1 * (y - x))
            elif y < x:
                heapq.heappush(stones, -1 * (x - y))
            
        if len(stones):
            return -1 * stones[0]
        return 0