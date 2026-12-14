class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def dfs(r, c, subWord):
            if subWord == len(word) - 1 and (0<= r < len(board)) and (0 <= c < len(board[0])) and board[r][c] == word[-1]:
                return True
            if not (0<= r < len(board)) or not (0 <= c < len(board[0])) or board[r][c] == "0" or subWord == len(word)-1 or (board[r][c] != word[subWord]):
                return False
            
            board[r][c] = "0"
            if dfs(r + 1, c, subWord + 1):
                return True
            if dfs(r - 1, c, subWord + 1):
                return True
            if dfs(r, c + 1, subWord + 1):
                return True
            if dfs(r, c - 1, subWord + 1):
                return True
            board[r][c] = word[subWord]
        
        for row in range(len(board)):
            for column in range(len(board[0])):
                if board[row][column] == word[0]:
                    if dfs(row, column, 0):
                        return True
        
        return False
