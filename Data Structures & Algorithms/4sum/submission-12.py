class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:

        seen = set()
        n = len(nums)
        nums.sort()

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
                left = j + 1
                right = n - 1
                while left < right:
                    thirdNum = nums[left]
                    fourthNum = nums[right]
                    total = firstNum + secondNum + thirdNum + fourthNum
                    if total < target:
                        left += 1
                    elif total > target:
                        right -= 1
                    else:
                        seen.add((firstNum, secondNum, thirdNum, fourthNum))
                        left += 1
                        right -= 1
        return list(seen)                        

        