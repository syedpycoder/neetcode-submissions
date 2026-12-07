class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        # The idea is to use prefixSum
        # prefixSum[j] - prefixSum[i] = k
        # then subarray i+1 to j has sum equal to k

        prefixArr = {0:1}
        currentSum = 0
        result = 0

        for num in nums:

            currentSum += num

            diff = currentSum -k

            result += prefixArr.get(diff, 0)

            prefixArr[currentSum] = prefixArr.get(currentSum, 0) + 1

        return result     

