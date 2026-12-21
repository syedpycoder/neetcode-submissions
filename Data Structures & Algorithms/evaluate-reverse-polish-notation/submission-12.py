class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []

        for token in tokens:

            if token.lstrip('-').isdigit():
                stack.append(int(token))
            else:
                num1 = stack.pop()
                num2 = stack.pop()
                if token == "+":
                    val = num1 + num2
                    stack.append(val)
                if token == "-":
                    val = num2 - num1
                    stack.append(val)
                if token == "*":
                    val = num2 * num1
                    stack.append(val)
                if token == "/":
                    val = int(num2/num1)
                    stack.append(val)
        return stack[-1]                            