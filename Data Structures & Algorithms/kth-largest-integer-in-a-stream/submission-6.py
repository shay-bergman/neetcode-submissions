class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.nums = nums
        
    def add(self, val: int) -> int:
        self.nums.append(val)
        minHeap = []
        for i in range(len(self.nums)):
            heapq.heappush(minHeap, self.nums[i])
            if len(minHeap) > self.k:
                heapq.heappop(minHeap)
        return minHeap[0]