class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        def dfs(r, c, count):
            if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] == "#":
                return
            if (len(word)-1) == count:
                return True
            saved = board[r][c]
            board[r][c] = "#"
            if r + 1 < rows and board[r+1][c] == word[count+1]:
                if dfs(r+1, c, count+1):
                    return True
            if r-1 >= 0 and board[r-1][c] == word[count+1]:
                if dfs(r-1,c,count+1):
                    return True
            if c+1 < cols and board[r][c+1] == word[count+1]:
                if dfs(r,c+1,count+1):
                    return True
            if c-1 >= 0 and board[r][c-1] == word[count+1]:
                if dfs(r,c-1,count+1):
                    return True
            board[r][c] = saved
            return False
        
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == word[0]:
                    if dfs(i, j, 0):
                        return True
        return False
        