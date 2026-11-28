class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        
        n = len(nums)
        total = 0
        for i in range(n):
            current = 0
            seen = set()
            for j in range(i, n):
                seen.add(nums[j])
                current += len(seen) ** 2 
            total += current
        return total        
            

