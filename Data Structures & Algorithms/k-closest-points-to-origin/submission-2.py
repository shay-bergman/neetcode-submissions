
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = [(x**2 + y**2, [x, y]) for x, y in points]
        res = []
        heapq.heapify(distances)
        for _ in range(k):
            res.append(heapq.heappop(distances)[1])
        return res

        