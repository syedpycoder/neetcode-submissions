class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        numDict = collections.Counter(nums)
        uniqueElements = list(numDict.keys())
        sortedList = sorted(uniqueElements, key = lambda x:numDict[x], reverse=True)[:k]
        return sortedList

