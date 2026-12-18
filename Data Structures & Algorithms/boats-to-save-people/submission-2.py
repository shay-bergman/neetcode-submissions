class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        L, R = 0, len(people) - 1
        boats = 0
        while L <= R:
            if people[R] + people[L] <= limit:
                L += 1
            R, boats = R - 1, boats + 1
        return boats
                


            
        
