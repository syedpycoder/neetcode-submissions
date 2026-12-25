class Solution:
    def decodeString(self, s: str) -> str:

        stack = []
        currentString = ""
        currentNumber = 0

        for ch in s:
            if ch.isdigit():
                currentNumber = currentNumber * 10 + int(ch)

            elif ch == "[":
                stack.append((currentNumber, currentString))
                currentNumber = 0
                currentString = ""

            elif ch == "]":
                previousNumber, previousString = stack.pop()
                currentString = previousString + previousNumber * currentString

            else:
                currentString += ch

        return currentString                     
        