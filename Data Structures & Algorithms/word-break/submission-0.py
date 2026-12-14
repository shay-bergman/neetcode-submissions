class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        cache = set()

        def helper(s, i):
            if i == len(s):
                return True
            if i in cache:
                return False
            
            for word in wordDict:
                if s[i: i + len(word)] == word and helper(s, i + len(word)):
                    return True
            cache.add(i)
            return False
        
        return helper(s, 0)

            



        