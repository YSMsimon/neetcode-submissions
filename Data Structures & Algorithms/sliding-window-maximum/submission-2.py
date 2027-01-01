class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = collections.deque()
        res = []
        left = 0

        for right in range(len(nums)):
            
            while q and nums[q[-1]] < nums[right]:
                q.pop()

            q.append(right)
            
            while right - left + 1 >= k:
                
                res.append(nums[q[0]])
                if left == q[0]:
                    q.popleft()

                left += 1



        return res