class Solution:
    def makeGood(self, s: str) -> str:

        stack = []

        for ch in s:

            if stack and stack[-1] != ch:
                if stack[-1] == ch.lower() or stack[-1] == ch.upper():
                    stack.pop()
                else:
                    stack.append(ch)
            else:
                stack.append(ch)

        return "".join(stack)                    
        
