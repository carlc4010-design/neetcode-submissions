class Solution:
    def partition(self, s: str) -> List[List[str]]:
        path = []
        res= []
        n = len(s)
        def bt(start):
            if start == n:
                res.append(path[:])
                return
            for i in range(start,len(s)):
                part =s[start:i+1]
                if  part == part[::-1]:
                    path.append(part)
                    bt(i+1)
                    path.pop()
        bt(0)
        return res