class Solution:
    def minOperations(self, logs: List[str]) -> int:

        stack = []

        for log in logs:
            if log == "../":
                if stack:
                   stack.pop()
            elif log[0].isalnum():
                stack.append(log)
            elif log == "./":
                continue

        return len(stack)                