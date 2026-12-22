class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for r in range(9):
            row_num = set()
            for c in range(9):
                if board[r][c] == '.':
                    continue
                elif board[r][c] not in row_num:
                    row_num.add(board[r][c])
                else:
                    return False
        for c in range(9):
            row_num = set()
            for r in range(9):
                if board[r][c] == '.':
                    continue
                elif board[r][c] not in row_num:
                    row_num.add(board[r][c])
                else:
                    return False
        for row_count in range(0, 9, 3):
            for column_count in range(0, 9, 3):
                row_num = set()
                for row in range(row_count, row_count + 3):
                    for column in range(column_count, column_count + 3):
                        if board[row][column] == '.':
                            continue
                        elif board[row][column] not in row_num:
                            row_num.add(board[row][column])
                        else:
                            return False
        return True


        