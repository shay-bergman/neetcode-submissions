class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # #sol 1 (O(nlogn)):
        # return sorted(s) == sorted(t)

        #sol 2 (O(n)):
        if len(s) != len(t):
            return False

        hashmap_1 = {}
        for char in s:
            if char in hashmap_1:
                hashmap_1[char] += 1
            else: 
                hashmap_1[char] = 1
        
        hashmap_2 = {}
        for char in t:
            if char in hashmap_2:
                hashmap_2[char] += 1
            else: 
                hashmap_2[char] = 1
        
        for char in s:
            if (char not in t) or (hashmap_1[char] != hashmap_2[char]):
                return False
        return True