class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        

        setNum = sorted(set(nums))
        longestStreak = 0
        i = 0
        j = 0
        n = len(setNum)

        while i < n:
            j = i
            currentStreak = 1
            while j < n-1 and setNum[j]+1 == setNum[j+1]:
                currentStreak += 1
                j += 1    
            longestStreak = max(currentStreak, longestStreak)
            i += currentStreak
        return longestStreak       
