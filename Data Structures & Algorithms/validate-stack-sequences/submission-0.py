class Solution:
    def validateStackSequences(self, pushed: List[int], popped: List[int]) -> bool:

        stack = []

        for element in pushed:
            stack.append(element)
            while stack and stack[-1] == popped[0]:
                stack.pop()
                popped.pop(0)
        return not stack        
        
