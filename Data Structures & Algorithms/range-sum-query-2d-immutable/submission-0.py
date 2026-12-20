class NumMatrix:
    matrix: List[List[int]]
    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix      

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        sum = 0
        for i in range(row2 - row1 + 1):
            for j in range(col2 - col1 + 1):
                sum += self.matrix[i + row1][j + col1]
        return sum


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)