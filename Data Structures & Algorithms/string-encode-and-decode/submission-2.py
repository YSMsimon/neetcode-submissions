class Solution:

    def encode(self, strs: List[str]) -> str:
        st = ''
        for s in strs:
            st += str(len(s)) + '#' + s
        return st
    def decode(self, s: str) -> List[str]:
        i = 0
        res = []
        while i < len(s):
            num = ''
            while s[i] != '#':
                num += s[i]
                i += 1
            num = int(num)
            res.append(s[i + 1: i + 1 + num])
            i += num + 1
        return res
