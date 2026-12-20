class Solution:
    def validPalindrome(self, s: str) -> bool:
        def ispali(left, right):
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True
        
        left, right = 0, len(s) - 1
        while left < right:
            if s[left] != s[right]:
                return ispali(left + 1, right) or ispali(left, right - 1)
            left += 1
            right -= 1
        return True