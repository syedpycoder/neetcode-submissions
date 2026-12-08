class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        intervals.sort(key=lambda x:x[0], reverse=False)
        n = len(intervals)
        result = []

        for i in range(1, n):

            if intervals[i][0] > intervals[i-1][1]:
                result.append(intervals[i-1])
            else:
                intervals[i] = [intervals[i-1][0], max(intervals[i-1][1], intervals[i][1])]

        result.append(intervals[-1])

        return result            
        