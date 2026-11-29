class Solution:
    def equalDigitFrequency(self, s: str) -> int:
        
        n = len(s)
        countDigit = 0
        seen = set()

        for i in range(n):
            subString = ''
            subDict = {}
            for j in range(i, n):
                subString += s[j]
                if s[j] not in subDict:
                    subDict[s[j]] = 1
                else:
                    subDict[s[j]] += 1
                if len(set(subDict.values())) == 1:
                    seen.add(subString)       
        return len(seen)                


                
