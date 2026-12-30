class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []

        for cur_idx, cur_temp in enumerate(temperatures):
            while stack and stack[-1][0] < cur_temp:
                temp, idx = stack.pop()
                res[idx] = cur_idx - idx
            stack.append((cur_temp, cur_idx))
        
        return res