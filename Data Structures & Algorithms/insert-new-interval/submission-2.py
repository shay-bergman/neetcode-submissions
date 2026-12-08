class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        newS, newE = newInterval[0], newInterval[1]
        InsertStartIndex, InsertEndIndex = 0, len(intervals)
        for i in range(len(intervals)):
            currS, currE = intervals[i][0], intervals[i][1] 
            if newS > currE:
                InsertStartIndex += 1
                continue
            elif newE < currS:
                InsertEndIndex = i
                break
            else:
                newS = min(newS, currS)
                newE = max(newE, currE)
        intervals = intervals[:InsertStartIndex] + [[newS, newE]] + intervals[InsertEndIndex:]
        return intervals


