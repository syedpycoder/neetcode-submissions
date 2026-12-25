class Solution:
    def simplifyPath(self, path: str) -> str:
        
        pathSplit = path.split("/")
        stack = []
        newPath = ""

        for element in pathSplit:

            if element == "..":
                if stack:
                    stack.pop()
            elif element == "." or element == "":
                continue
            else:
                stack.append(element)

        for element in stack:
            newPath += "/"+element

        if newPath:
            return newPath
        else:
            return "/"                            