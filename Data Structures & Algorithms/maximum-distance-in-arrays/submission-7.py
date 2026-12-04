class Solution:
    def maxDistance(self, arrays: List[List[int]]) -> int:

        maxValue = arrays[0][-1]
        minValue = arrays[0][0]
        m = len(arrays)
        maxDiff = float('-inf')

        for i in range(1, m):

            diff1 = abs(arrays[i][-1] - minValue)
            diff2 = abs(maxValue - arrays[i][0])

            maxDiff = max(maxDiff, max(diff1, diff2))

            maxValue = max(maxValue, arrays[i][-1])
            minValue = min(minValue, arrays[i][0])

        return maxDiff    


