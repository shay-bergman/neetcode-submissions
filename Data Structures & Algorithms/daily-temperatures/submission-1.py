class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        results = [0]*len(temperatures)
        stack = []
        for i in range(len(temperatures)):
            while stack and temperatures[i] > stack[-1][0]:
                cur_index = stack.pop()[1]
                results[cur_index] = i - cur_index
            stack.append((temperatures[i],i))
        return results


             