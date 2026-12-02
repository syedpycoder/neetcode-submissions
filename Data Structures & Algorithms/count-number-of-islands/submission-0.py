class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        rows = len(grid)
        columns = len(grid[0])

        numIslands = 0

        def dfs(r,c):

            if r < 0 or r >= rows or c < 0 or c >= columns or grid[r][c] != '1':
                return

            grid[r][c] = '0'

            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)

        for i in range(rows):
            for j in range(columns):
                if grid[i][j] == '1':
                    numIslands += 1
                    dfs(i, j)

        return numIslands                    
        