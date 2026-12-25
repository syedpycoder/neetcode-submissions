class Solution:
    def decodeString(self, s: str) -> str:

        stack = []
        currentString = ""
        currentNumber = 0

        for ch in s:

            if ch.isdigit():
                currentNumber = currentNumber * 10 + int(ch)

            elif ch == '[':
                stack.append((currentString, currentNumber))
                currentString = ""
                currentNumber = 0

            elif ch == "]":
                previousString, previousNumber = stack.pop()
                currentString = previousString + currentString * previousNumber  

            else:
                currentString += ch

        return currentString                
        