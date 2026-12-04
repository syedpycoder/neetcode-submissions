class Solution:
    def maxDistance(self, arrays: list[list[int]]) -> int:

        maxValue = arrays[0][-1]
        minValue = arrays[0][0]
        result = float('-inf')

        m = len(arrays)

        for i in range(1, m):

            diff1 = abs(arrays[i][-1] - minValue)
            diff2 = abs(maxValue - arrays[i][0])

            result = max(result, max(diff1, diff2))

            minValue = min(minValue, arrays[i][0])
            maxValue = max(maxValue, arrays[i][-1])

        return result    
        