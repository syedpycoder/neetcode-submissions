class Solution:

    def encode(self, strs: List[str]) -> str:

        encodedString = ""
        for string in strs:
            encodedString += str(len(string))+"#"+string 
        return encodedString  
   

    def decode(self, s: str) -> List[str]:
        
        stringDigit = ''
        n = len(s)
        i, j = 0, 0
        result = []
        while i < n:
            while s[j] != '#':
                j += 1
            stringLength = int(s[i:j])
            i = j + 1
            j = i + stringLength
            word = s[i:j]
            result.append(word)
            i = j
        return result    

                 
           
        
            
           