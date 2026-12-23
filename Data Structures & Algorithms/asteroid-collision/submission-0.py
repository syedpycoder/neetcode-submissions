class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:

        stack = []

        for element in asteroids:
            if stack:
                if stack[-1] > 0 and element < 0:
                    while stack and abs(stack[-1]) <= abs(element):
                        if abs(stack[-1]) == abs(element):
                            stack.pop()
                            break
                        else:
                            stack.pop()

                            if not stack or stack[-1] < 0:
                                stack.append(element) 
                                break

                            if stack and abs(stack[-1]) > abs(element):
                                break
                else:
                    stack.append(element)
            else:
                stack.append(element)
        return stack                                       
        