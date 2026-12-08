class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        intervals.append(newInterval)
        intervals.sort(key=lambda x:x[0], reverse=False)
        n = len(intervals)
        result = []

        for i in range(1, n):

            if intervals[i][0] > intervals[i-1][1]:
                result.append(intervals[i-1])
            else:
                intervals[i] = [intervals[i-1][0], max(intervals[i][1], intervals[i-1][1])] 

        result.append(intervals[-1])

        return result           
        