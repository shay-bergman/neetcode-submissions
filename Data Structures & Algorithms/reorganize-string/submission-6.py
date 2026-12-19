class Solution:
    def reorganizeString(self, s: str) -> str:
        out, maxH, count = [''] * len(s), [], {}
        for c in s:
            count[c] = 1 + count.get(c, 0)
        for c in count:
            if count[c] > (len(s) + 1) // 2:
                return ''
            heapq.heappush(maxH, (-count[c], c))
        
        i = 0
        while maxH:
            minusFreq, c = heapq.heappop(maxH)
            freq = -minusFreq
            for _ in range(freq):
                if i >= len(out):
                    i = 1
                out[i] = c
                i += 2
        return ''.join(out)