class Solution:
    def partition(self, s: str) -> List[List[str]]:
        path = []
        res= []
        n = len(s)
        def bt(i):
            if i == n:
                res.append(path[:])
                return
            for j in range(i,len(s)):
                if  s[i:j+1] == s[i:j+1][::-1]:
                    path.append(s[i:j+1])
                    bt(j+1)
                    path.pop()
        bt(0)
        return res