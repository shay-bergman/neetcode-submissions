class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        seen, prereqs = set(), {}
        for c1, c2 in prerequisites:
            if not c1 in prereqs:
                prereqs[c1] = []
            prereqs[c1].append(c2)
        
        def helper(c):
            if c in seen:
                return False
            if c not in prereqs:
                return True

            seen.add(c)
            for pre in prereqs[c]:
                if not helper(pre):
                    return False
            seen.remove(c)
            del prereqs[c]
            return True

        for c in list(prereqs.keys()):
            if not helper(c):
                return False
        return True
        

        