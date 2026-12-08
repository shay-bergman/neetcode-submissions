class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.nums = nums
        self.minHeap = []
        for i in range(len(nums)):
            heapq.heappush(self.minHeap, self.nums[i])
            if len(self.minHeap) > k:
                heapq.heappop(self.minHeap)
        
    def add(self, val: int) -> int:
        self.nums.append(val)
        heapq.heappush(self.minHeap, val)
        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)
        return self.minHeap[0]