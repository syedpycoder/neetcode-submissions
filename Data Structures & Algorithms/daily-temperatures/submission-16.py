class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        n = len(temperatures)
        result = [0] * n
        stack = []

        for pos, value in enumerate(temperatures):
            while stack and stack[-1][1] < value:
                val = stack.pop()
                pos1, temp1 = val
                result[pos1] = (pos-pos1)
            stack.append((pos,value))
        return result        
