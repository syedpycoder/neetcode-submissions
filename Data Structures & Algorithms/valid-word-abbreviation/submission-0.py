class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:

        i = 0
        digit = ""

        for j in range(len(abbr)):
            if abbr[j].isdigit():
                if not digit and abbr[j] == "0":
                    return False
                else:
                    digit += abbr[j]
            else:
                if digit:
                    i += int(digit)
                    if i >= len(word) or word[i] != abbr[j]:
                        return False
                    digit = ""    
                i += 1

        if digit:
            i += int(digit)

        return i == len(word)                                  
        