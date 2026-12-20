class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        resp = []
        count = {}
        freq = [[]for i in range(len(nums) + 1)]
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1
        for num, ct in count.items():
            freq[ct].append(num)
        for i in range(len(freq) -1, 0, -1):
            for num in freq[i]:
                resp.append(num)
                if len(resp) == k:
                    return resp