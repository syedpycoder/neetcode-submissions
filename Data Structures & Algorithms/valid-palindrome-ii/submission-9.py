class Solution:
    def validPalindrome(self, s: str) -> bool:
        
        left = 0
        right = len(s) - 1
        count = 0

        def check(left, right):

            while left <= right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True        

        while left <= right:
            if s[left] != s[right]:

                if s[left+1] == s[right]:
                    if check(left+1, right):
                        return True

                if s[left] == s[right-1]:
                    if check(left, right-1):
                        return True
                return False
            
            left += 1
            right -= 1                    
              
        return True                            

                