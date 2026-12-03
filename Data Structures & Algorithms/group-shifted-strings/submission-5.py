from typing import List


class Solution:
    def groupStrings(self, strings: List[str]) -> List[List[str]]:
        charDict = {}

        for element in strings:
            if len(element) not in charDict:
                charDict[len(element)] = [element]
            else:
                charDict[len(element)].append(element)

        def checkShift(stringName):
            gaps = []
            for i in range(1, len(stringName)):
                diff = ord(stringName[i]) - ord(stringName[i - 1])
                if diff < 0:
                    diff += 26
                gaps.append(diff)

            return tuple(gaps)

        result = []
        for bucket in charDict.values():
            groups = {}
            for element in bucket:
                key = checkShift(element)
                groups.setdefault(key, []).append(element)

            result.extend(groups.values())

        return result