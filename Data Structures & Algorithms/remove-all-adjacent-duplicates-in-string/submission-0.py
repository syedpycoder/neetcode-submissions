class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []

        for ch in s:
            if stack:
                if stack[-1] == ch:
                    stack.pop()
                else:
                    stack.append(ch)    
            else:
                stack.append(ch) 

        result = "".join(stack)

        return result           
                 
