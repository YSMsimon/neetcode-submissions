class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i = 0
        j = 0
        st = []
        while i < len(word1) and i < len(word2):
            st.append(word1[i])
            st.append(word2[j])
            i += 1
            j += 1
        st.append(word1[i:])
        st.append(word2[j:])
        return "".join(st)
        