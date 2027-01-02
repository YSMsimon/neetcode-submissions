class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)

        res = right + 1

        while left <= right:
            mid = (left + right) // 2

            total_time = 0
            
            for pile in piles:
                total_time += math.ceil(pile / mid)
            
            if total_time <= h:
                right = mid - 1
                res = min(res, mid)
            elif total_time > h:
                left = mid + 1

        return res
        