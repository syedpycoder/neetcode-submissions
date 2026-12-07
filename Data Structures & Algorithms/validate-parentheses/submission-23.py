class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        pair = {"{":"}", "[":"]","(":")"}

        for ch in s:

            if ch in ["{", "[","("]:
                stack.append(ch)
            else:
                if stack:
                   val = stack.pop()
                   matchPair = pair[val]  
                   if matchPair != ch:
                      return False
                else:
                    return False      

        if stack:
            return False
        else:
            return True                

       