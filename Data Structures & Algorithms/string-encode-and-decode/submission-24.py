class Solution:

    def encode(self, strs: List[str]) -> str:
        encodeString = ""
        for element in strs:
            encodeString += str(len(element))+"#"+element
        return encodeString    

    def decode(self, s: str) -> List[str]:

        result = []
        n = len(s)
        i, j = 0,0

        while i < n:
            while s[j] != '#':
                j += 1
            digit = int(s[i:j])
            i = j + 1
            j = i + digit
            word = s[i:j]
            result.append(word)
            i = j
        return result    
            

