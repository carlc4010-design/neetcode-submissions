class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        tmp = False
        m = len(matrix[0])
        n = len(matrix)
        for i in range(n):
            if matrix[i][0] == 0:
                tmp = True
        for j in range(m):
            if matrix[0][j] == 0:
                matrix[0][0] = 0
        for i in range(1,n):
            for j in range(1,m):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0
        for i in range(1,n):
            for j in range(1,m):
                if matrix[0][j] == 0:
                    matrix[i][j] = 0
                if matrix[i][0] ==0:
                    matrix[i][j]= 0
        if matrix[0][0] == 0:    
            for j in range(m):
                matrix[0][j] = 0
        if tmp == True:
            for i in range(n):
                matrix[i][0] = 0
        