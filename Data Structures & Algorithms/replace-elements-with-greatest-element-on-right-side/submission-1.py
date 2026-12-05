class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # # brute:
        # for i in range(len(arr) - 1):
        #     arr[i] = max(arr[i+1:])
        # arr[-1] = -1
        # return arr
        
        # opt
        right_max = -1
        for i in range(len(arr) - 1, -1, -1):
            new_max = max(arr[i], right_max)
            arr[i] = right_max
            right_max = new_max
            
        return arr