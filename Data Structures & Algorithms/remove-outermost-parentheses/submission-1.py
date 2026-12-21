class Solution:
    def removeOuterParentheses(self, s: str) -> str:

        count1 = 0
        count2 = 0
        result = ""

        for ch in s:

            if ch == '(':
                count1 += 1
                if count1 > 1:
                    result += ch
            if ch == ')':
                count2 += 1
                if count2 < count1:
                    result += ch
            if count1 == count2:
                count1 = count2 = 0

        return result                        

        
