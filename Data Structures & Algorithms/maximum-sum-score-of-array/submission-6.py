class Solution:
    def maximumSumScore(self, nums: List[int]) -> int:
        

        leftArr = []
        rightArr = []
        leftSum = 0
        rightSum = 0
        n = len(nums)
        maxSum = float('-inf')

        for i in range(n):
            leftSum += nums[i]
            leftArr.append(leftSum)

        for j in range(n-1,-1,-1):
            rightSum += nums[j]
            rightArr.append(rightSum)

        rightArr = rightArr[::-1]

        for k in range(n):
            maxSum = max(maxSum,leftArr[k], rightArr[k])

        return maxSum            
