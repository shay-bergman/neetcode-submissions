class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        hist, maxH, q = {}, [], deque()
        for t in tasks:
            hist[t] = 1 + hist.get(t, 0)
        
        maxH = [(-hist[t], t) for t in hist]
        heapq.heapify(maxH)
        
        cycles = 0
        while maxH or q:
            cycles += 1
            if q and q[0][1] == cycles:
                t = q.popleft()[0]
                heapq.heappush(maxH, (-hist[t], t))
            if maxH:
                t = heapq.heappop(maxH)[1]
                hist[t] -= 1
                if hist[t]:
                    q.append((t, cycles + n + 1))
        return cycles
                    
            

        
