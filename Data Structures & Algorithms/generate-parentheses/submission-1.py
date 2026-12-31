class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        path = []
        res = []
        count = 2  *  n 
        def bt(i,j):
            if i >n or j > n:
                return  
            if i == n and j == n :
                res.append("".join(path)) 
                return 
            for c in "()":
                if c == "(":
                    if j < n:
                        path.append(c)
                        bt(i+1,j)
                        path.pop()
                if c == ")":
                    if  j < i:
                        path.append(c)
                        bt(i,j+1)
                        path.pop()
        bt(0,0)       
        return res

        