class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        dt = {0 : 1}
        total_sum = 0
        prefix_sum = 0
        for num in nums:
            prefix_sum += num
            prev_lst = prefix_sum - k
            if prev_lst in dt:
                total_sum += dt[prev_lst]
            if prefix_sum not in dt:
                dt[prefix_sum] = 0
            dt[prefix_sum] += 1
        return total_sum