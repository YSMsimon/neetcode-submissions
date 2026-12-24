class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        m = len(nums)
        ans = [0] * (2 * m)
        for i in range(m):
            ans[i] = ans[i + m] = nums[i]
        return ans