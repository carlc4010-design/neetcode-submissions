class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix[0])
        n = len(matrix)
        l = 0
        r = m*n
        while r>l:
            M = (r+l)//2
            i = int(M / m) 
            j = M % m 
            if target == matrix[i][j]:
                return True
            if target > matrix[i][j]:
                l = M +1
            else:
                r = M
        return False
        