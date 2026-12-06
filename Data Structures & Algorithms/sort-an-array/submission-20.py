class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        numDict = collections.Counter(nums)
        minNum = min(nums)
        maxNum = max(nums)
        i = 0

        for num in range(minNum, maxNum+1):
            if num in numDict:
                while numDict[num] > 0:
                    nums[i] = num
                    i += 1
                    numDict[num] -= 1

        return nums            
        