class Solution:
    def reverseString(self, s: List[str]) -> None:
        new_list = []
        for i in range(len(s) - 1, -1, -1):
            new_list.append(s[i])
        for i in range(len(new_list)):
            s[i] = new_list[i]
        return s