class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        currentSum = 0
        prefixArr = {0:1}
        result = 0

        for num in nums:
            currentSum += num
            diff = currentSum - k

            result += prefixArr.get(diff, 0)

            prefixArr[currentSum] = prefixArr.get(currentSum,0) + 1

        return result    
        