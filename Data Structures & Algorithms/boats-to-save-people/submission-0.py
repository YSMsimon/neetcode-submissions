class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()

        left = 0
        right = len(people) - 1
        count = 0
        while left <= right:
            ppl = people[left] + people[right]
            if ppl > limit:
                right -= 1
            else:
                left += 1
                right -= 1
            count += 1

        return count