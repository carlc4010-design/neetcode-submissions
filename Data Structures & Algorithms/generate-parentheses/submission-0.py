class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        path = []
        res = []
        count = 2  *  n 
        
        def bt(i,j,start):
            if i == n and j == n :
                res.append("".join(path)) 
                return 
            for v in range(start,count):
                for c in "()":
                    if c == "(":
                        if v != count-1:
                            path.append(c)
                            bt(i+1,j,v+1)
                            path.pop()
                    if c == ")":
                        if v!=0 and j < i:
                            path.append(c)
                            bt(i,j+1,v+1)
                            path.pop()
        bt(0,0,0)       
        return res