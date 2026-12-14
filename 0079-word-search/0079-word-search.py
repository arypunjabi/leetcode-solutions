class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def dfs(r, c, subWord, visit):
            if subWord == word:
                return True
            if not (0<= r < len(board)) or not (0 <= c < len(board[0])) or len(subWord) == word or (board[r][c] != word[len(subWord)]) or (r, c) in visit:
                return False
            
            visit.add((r,c))
            if dfs(r + 1, c, subWord + board[r][c], visit):
                return True
            if dfs(r - 1, c, subWord + board[r][c], visit):
                return True
            if dfs(r, c + 1, subWord + board[r][c], visit):
                return True
            if dfs(r, c - 1, subWord + board[r][c], visit):
                return True
            visit.remove((r,c))
        
        for row in range(len(board)):
            for column in range(len(board[0])):
                if board[row][column] == word[0]:
                    if dfs(row, column, "", set()):
                        return True
        
        return False
