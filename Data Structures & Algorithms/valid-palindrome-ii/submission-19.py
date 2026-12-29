class Solution:
    def validPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        while left < right:
            if s[left] != s[right]:
                return self.isPali(s[:left] + s[left + 1: ]) or self.isPali(s[:right] + s[right + 1:])
            left += 1
            right -= 1
        return True


    def isPali(self, s) -> bool:
        left = 0
        right = len(s) - 1
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True