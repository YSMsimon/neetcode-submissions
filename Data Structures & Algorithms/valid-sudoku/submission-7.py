class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = {}
        columns = {}
        squares = {}

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == '.':
                    continue
                
                if r not in rows:
                    rows[r] = set()
                if c not in columns:
                    columns[c] = set()
                if (r // 3, c // 3) not in squares:
                    squares[(r // 3, c // 3)] = set()
                if val in rows[r] or val in columns[c] or val in squares[(r // 3, c // 3)]:
                    return False
                rows[r].add(val)
                columns[c].add(val)
                squares[(r // 3, c // 3)].add(val)

        return True