class Solution:
    def isValid(self, s: str) -> bool:
        

        stack = []
        charDict = {"{":"}", "[":"]","(":")"}
        for ch in s:

            if ch in ["{","[","("]:
                stack.append(ch)
                print(stack)
            else:
                if not stack:
                   return False
                else:
                    val = stack.pop()
                    print(charDict[val])
                    print(ch)
                    if charDict[val] != ch:
                       return False        
        return len(stack) == 0                  