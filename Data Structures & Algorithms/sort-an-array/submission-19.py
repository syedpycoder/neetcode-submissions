class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        maxValue = max(nums)
        minValue = min(nums)
        n = len(nums)
        i = 0
        numDict = collections.Counter(nums)

        for num in range(minValue, maxValue+1):
            if num in numDict:
                count = numDict[num]
                for j in range(i, i+count):
                    nums[j] = num
                i += count

        return nums            
        