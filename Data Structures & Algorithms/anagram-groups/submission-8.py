class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagramDict = {}

        for element in strs:
            sortedElement = ''.join(sorted(element))
            if sortedElement not in anagramDict:
                anagramDict[sortedElement] = [element]
            else:
                anagramDict[sortedElement].append(element)

        result = list(anagramDict.values())

        return result             
        