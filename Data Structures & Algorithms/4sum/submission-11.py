class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:

        n = len(nums)
        nums.sort()
        seen = set()

        for i in range(n-3):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            if nums[i] + nums[i+1] + nums[i+2] + nums[i+3] > target:
                break
            if nums[i] + nums[n-3] + nums[n-2] + nums[n-1] < target:
                continue    
            firstNum = nums[i]
            for j in range(i+1, n-2):
                secondNum = nums[j]
                left = j+1
                right = n-1
                while left < right:
                    thirdNum = nums[left]
                    fourthNum = nums[right]
                    totalSum = firstNum + secondNum + thirdNum + fourthNum
                    if totalSum < target:
                        left += 1
                    elif totalSum > target:
                        right -= 1
                    else:
                        seen.add((firstNum, secondNum, thirdNum, fourthNum))
                        left += 1
                        right -= 1
        if not seen:
            return []
        else:
            return list(seen)                           

        