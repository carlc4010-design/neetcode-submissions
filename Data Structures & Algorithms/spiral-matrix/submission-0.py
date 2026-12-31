class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m = len(matrix[0])
        n = len(matrix)
        top = 0
        bot = n - 1
        left = 0
        right = m - 1
        res = []

        while True:
            # step1:left to right:
            for j in range(left, right + 1):
                res.append(matrix[top][j])
            if len(res) == m*n:
                return res
            top += 1
            # step2:from top to bot:
            for i in range(top, bot + 1):
                res.append(matrix[i][right])
            if len(res) == m*n:
                return res    
            right -= 1
            # step3: from right to left:
            for j in range(right, left - 1, -1):
                res.append(matrix[bot][j])
            if len(res) == m*n:
                return res
            bot -= 1
            # step4: from bot to top
            for i in range(bot, top - 1, -1):
                res.append(matrix[i][left])
            if len(res) == m*n:
                return res  
            left += 1

        return res
