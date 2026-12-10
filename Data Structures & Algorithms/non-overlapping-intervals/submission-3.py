class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x: x[0])
        res, prev = 0, intervals[0][1]
        for interval in intervals[1:]:
            if interval[0] < prev:
                res += 1
                prev = min(prev, interval[1])
            else:
                prev = interval[1]
        return res
        