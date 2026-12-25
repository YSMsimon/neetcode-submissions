class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        pre = [0] * len(nums)
        post = [0] * len(nums)
        prefix = 1
        for i in range(len(nums)):
            pre[i] = prefix
            prefix *= nums[i]
        postfix = 1
        for i in range(len(nums)-1, -1, -1):
            post[i] = postfix
            postfix *= nums[i]
        res = []
        for i in range(len(nums)):
            res.append(pre[i] * post[i])
        return res
        
        