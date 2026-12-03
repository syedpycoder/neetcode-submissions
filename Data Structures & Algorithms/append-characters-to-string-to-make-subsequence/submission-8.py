class Solution:
    def appendCharacters(self, s: str, t: str) -> int:

        # c o a c h i n g
        # c o d i n g

        n = len(s)
        m = len(t)
        i = j = 0

        while i < n and j < m:
            if s[i] == t[j]:
                i += 1
                j += 1
            else:
                i += 1

        return m - j        

        