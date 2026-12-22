class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = {}
        rows = {}
        squares = {}

        for r in range(len(board)):
            for c in range(len(board[r])):
                if board[r][c] == '.':
                    continue

                if c not in cols:
                    cols[c] = set()
                if r not in rows:
                    rows[r] = set()
                if (r // 3, c //3) not in squares:
                    squares[(r // 3, c //3)] = set()

                if board[r][c] in cols[c] or board[r][c] in rows[r] \
                or board[r][c] in squares[(r // 3, c // 3)]:
                    return False
                else:
                    if c not in cols:
                        cols[c] = set()
                    cols[c].add(board[r][c])
                    if r not in rows:
                        rows[r] = set()
                    rows[r].add(board[r][c])
                    if (r // 3, c // 3) not in squares:
                        squares[(r // 3, c // 3)] = set()
                    squares[(r // 3, c // 3)].add(board[r][c])
        return True