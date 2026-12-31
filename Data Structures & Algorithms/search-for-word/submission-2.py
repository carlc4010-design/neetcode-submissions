class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board[0])
        n = len(board)
        def bt(start,i,j):
            if start == len(word):
                return True
            if i < 0 or j< 0 or i >= n or j>=m:
                return False
            if board[i][j] != word[start]:
                return False
            tmp = board[i][j] 
            board[i][j] = "#"
            top = bt(start+1,i-1,j)
            bot = bt(start+1,i+1,j)
            left= bt(start+1,i,j-1)
            right=bt(start+1,i,j+1)
            board[i][j] = tmp
            return top or bot or left or right
        for i in range(n):
            for j in range(m):
                if board[i][j] == word[0]:
                    if bt(0,i,j):
                        return True
        return False
        
        