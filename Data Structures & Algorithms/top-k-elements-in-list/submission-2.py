class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # count freqs
        hist = {}
        for n in nums:
            hist[n] = 1 + hist.get(n, 0)
        
        # iterate of the hist maintaining a k-sized min heap
        minHeap = []
        for n in hist:
            heapq.heappush(minHeap, (hist[n], n))
            if len(minHeap) > k:
                heapq.heappop(minHeap)
        return [t[1] for t in minHeap]

        