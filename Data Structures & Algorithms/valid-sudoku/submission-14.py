class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        n = len(board)
        setRows = [set() for _ in range(n)]
        setCols = [set() for _ in range(n)]
        setBox = [set() for _ in range(n)]

        for i in range(n):
            for j in range(n):

                num = board[i][j]

                if num == '.':
                    continue
                else:
                    boxId = (i//3) * 3 + j//3
                    if num in setRows[i] or num in setCols[j] or num in setBox[boxId]:
                        return False
                    else:
                        setRows[i].add(num)
                        setCols[j].add(num)
                        setBox[boxId].add(num)
        return True                        
        