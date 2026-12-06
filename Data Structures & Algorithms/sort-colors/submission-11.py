class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        numDict = collections.Counter(nums)
        i = 0
        n = len(nums)

        for _ in range(n):

            if numDict[0] > 0:
                nums[i] = 0
                i += 1
                numDict[0] -= 1
            elif numDict[1] > 0:
                nums[i] = 1
                i += 1
                numDict[1] -= 1
            elif numDict[2] > 0:
                nums[i] = 2
                i += 1
                numDict[2] -= 1

        