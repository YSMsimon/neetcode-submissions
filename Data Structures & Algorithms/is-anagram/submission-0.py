class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        l1 = []
        l2 = []

        for element in s:
            l1.append(element)
        for element in t:
            l2.append(element)
        
        l1.sort()
        l2.sort()

        if l1 == l2:
            return True
        else:
            return False