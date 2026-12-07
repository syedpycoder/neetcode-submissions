class Solution:
    def calPoints(self, operations: List[str]) -> int:
        
        stack = []

        for op in operations:

            if op not in ["D","C","+"]:
                stack.append(int(op))
            elif op == '+':
                newVal = stack[-1] + stack[-2]
                stack.append(newVal)
            elif op == 'D':
                lastVal = stack[-1]
                stack.append(2*lastVal)
            elif op == 'C':
                stack.pop()

        result = sum(stack)

        return result                    
