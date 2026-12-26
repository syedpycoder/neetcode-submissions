class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        left1 = 0
        left2 = 0
        right1  = len(word1) 
        right2 = len(word2)
        result = ""

        while left1 < right1 or left2 < right2:

            if left1 < right1 and left2 < right2:
                result += word1[left1] + word2[left2]
                left1 += 1
                left2 += 1
            elif left1 == right1 and left2 < right2:
                result += word2[left2]
                left2 += 1
            elif left1 < right1 and left2 == right2:
                result += word1[left1]
                left1 += 1
        return result                 

