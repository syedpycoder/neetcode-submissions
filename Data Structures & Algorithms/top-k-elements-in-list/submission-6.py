class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        numDict = collections.Counter(nums)

        sortedNums = sorted(numDict.keys(), key = lambda x:numDict[x], reverse=True)[:k]

        return sortedNums
        