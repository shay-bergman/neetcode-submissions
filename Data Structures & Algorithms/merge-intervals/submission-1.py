class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        intervals.sort(key = lambda x: x[0])
        prev, out = intervals[0], []
        
        for i in range(1, len(intervals)):
            if intervals[i][0] <= prev[1]:
                mergedEnd = max(intervals[i][1], prev[1])
                mergedStart = min(intervals[i][0], prev[0])
                prev = [mergedStart, mergedEnd]
            else:
                out.append(prev)
                prev = intervals[i]
        out.append(prev)
        return out
                
        
