class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        

        setNum = set(nums)
        longestStreak = 0

        for num in nums:
            if num-1 not in setNum:
                currentNum = num
                currentStreak = 1
                while currentNum+1 in setNum:
                    currentStreak += 1
                    currentNum += 1
                longestStreak = max(longestStreak, currentStreak)
        return longestStreak            