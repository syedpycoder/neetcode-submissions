class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix
        sumAdd = 0
        self.rows = len(matrix)
        self.cols = len(matrix[0])
        self.prefix = {}
        for r in range(self.rows):
            for c in range(self.cols):
                sumAdd += self.matrix[r][c]
                self.prefix[(r,c)] = sumAdd

        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:

        result = 0

        for r in range(row1, row2+1):
            if col1 - 1 >= 0:
                result += self.prefix[(r,col2)] - self.prefix[(r,col1-1)]
            else:
                if r-1 >= 0:
                    result += self.prefix[(r,col2)] - self.prefix[(r-1,self.cols-1)]
                else:
                    result += self.prefix[(r,col2)]
        return result            
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)