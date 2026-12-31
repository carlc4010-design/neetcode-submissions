class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        path = []
        res = []
        count = 2  *  n 
        def bt(i,j):
          
            if i == n and j == n :
                res.append("".join(path)) 
                return 
            if i < n:
                path.append("(")
                bt(i+1,j)
                path.pop()
    
            if  j < i:
                path.append((")"))
                bt(i,j+1)
                path.pop()
        bt(0,0)       
        return res

        