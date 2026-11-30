class Solution:
    def elementInNums(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums)
        mod = 2 * n
        modDict = {}
        varr = nums[:]
        x = 1
        result = []

        for i in range(n+1):
            modDict[i] = nums[i:]
        
            

        for j in range(n+1, 2*n):
            modDict[j] = varr[:x]
            x += 1

        for query in queries:
            time, index = query 
            timeMod = time % mod
            arrAtTime = modDict[timeMod]
            if arrAtTime:
                if index < len(arrAtTime):
                   result.append(arrAtTime[index])
                else:
                   result.append(-1)   
            else:
                result.append(-1)

        return result               


