class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        n = len(nums)
        j = 0

        for i in range(n):
            if nums[i] != 0:
                nums[j] = nums[i]
                j += 1
        
        numZeros = n - j

        for k in range(1, numZeros+1):
            nums[-k] = 0