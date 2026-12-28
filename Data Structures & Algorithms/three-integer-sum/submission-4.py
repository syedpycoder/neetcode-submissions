class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()
        seen = set()
        n = len(nums)

        for i in range(n-2):
            firstNum = nums[i]
            left = i + 1
            right = n - 1
            while left < right:
                secondNum = nums[left]
                thirdNum = nums[right]
                total = firstNum + secondNum + thirdNum
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    seen.add((firstNum, secondNum, thirdNum))
                    left += 1
                    right -= 1
        return list(seen)                    

       