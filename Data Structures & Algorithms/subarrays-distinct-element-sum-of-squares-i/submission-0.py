class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        
        n = len(nums)
        total = 0
        for i in range(n):
            current = 0
            seen = set()
            for j in range(i, n):
                seen.add(nums[j])
                squareSum = len(seen) ** 2
                current += squareSum 
            total += current
        return total        
            

