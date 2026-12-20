class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        resp = []
        nums.sort()
        for idx, val in enumerate(nums):
            
            if nums[idx - 1] == val and idx > 0:
                continue
            left, right = idx + 1, len(nums) - 1
            while left< right:
                threeSum = nums[left] + nums[right] + val
                if threeSum > 0:
                    right -= 1
                elif threeSum < 0:
                    left += 1
                else:
                    resp.append([nums[left] , nums[right], val])
                    left += 1
                    while nums[left] == nums[left -1] and left < right:
                        left += 1
        return resp
            