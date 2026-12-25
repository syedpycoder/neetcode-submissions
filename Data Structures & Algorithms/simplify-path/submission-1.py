class Solution:
    def simplifyPath(self, path: str) -> str:

        stack = []
        pathSplit = path.split("/")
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

        if not newPath:
            return "/"
        else:
            return newPath        

        