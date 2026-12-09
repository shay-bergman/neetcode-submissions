class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Bucket sort
        
        # build hist
        hist = {}
        for n in nums:
            hist[n] = 1 + hist.get(n, 0)
        
        # iterate over hist and fill freqs
        freqs = [[] for _ in range(len(nums) + 1)]
        for n in hist:
            freqs[hist[n]].append(n)
        
        # iterate backwards over freqs and fill k elements in out
        out = []
        for i in range(len(freqs) - 1, -1, -1):
            while k > 0 and freqs[i]:
                out.append(freqs[i].pop())
                k -= 1
        return out

        # time - O(n) to build hist, O(n) to build freqs, O(k) to fill out
        # space - O(n) for hist, O(n) freqs, O(k) for out
        # overall - O(n), O(k)

            
            