class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        L = currAvg = res = 0
        for R in range(len(arr)):
            currAvg += (arr[R] / k)
            if R - L == k - 1:
                if currAvg >= threshold:
                    res += 1
                currAvg -= (arr[L] / k)
                L += 1            
        return res
        