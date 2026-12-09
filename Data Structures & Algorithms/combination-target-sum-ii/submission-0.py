class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        curr, out = [], []
        
        def helper(i, target):
            if not target:
                out.append(curr.copy())
                return
            if i >= len(candidates) or target < 0:
                return
            
            # choose candidates[i]
            curr.append(candidates[i])
            helper(i+1, target - candidates[i])
            curr.pop()

            # dont take dupes of candidates[i]
            while i+1 < len(candidates) and candidates[i] == candidates[i+1]:
                i += 1
            helper(i+1, target)
        
        helper(0, target)
        return out
            
    # time - O(2^n) for all recursive calls
    # space - O(2^n) for all recursive calls
    # overall - O(2^n) for all recursive calls