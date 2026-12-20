class Solution:
    def isValid(self, s: str) -> bool:


        stack = []
        charDict = {"{":"}","[":"]","(":")"}

        for ch in s:
            if ch in ["{","(","["]:
                stack.append(ch)
            else:
                if not stack:
                    return False
                else:
                    if stack:
                        val = stack.pop()
                        if charDict[val] != ch:
                            return False
        return len(stack) == 0                    

        