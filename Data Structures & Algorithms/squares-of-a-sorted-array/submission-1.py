class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:

        left = 0
        right = len(nums)-1
        result = []

        while left <= right:
            if nums[left] * nums[left] < nums[right] * nums[right]:
                result.append(nums[right]*nums[right])
                right -= 1
            else:
                result.append(nums[left] * nums[left])
                left += 1
        return result[::-1]            
        