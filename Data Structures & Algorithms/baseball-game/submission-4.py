class Solution:
    def calPoints(self, operations: List[str]) -> int:

        stack = []

        for op in operations:

            if op == "+":
                sumTotal = stack[-1] + stack[-2]
                stack.append(sumTotal)
            elif op == "C":
                stack.pop()
            elif op == 'D':
                last = stack[-1]
                stack.append(2*last)
            else:
                stack.append(int(op))

        return sum(stack)                    
        