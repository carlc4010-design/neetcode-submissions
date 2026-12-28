from collections import defaultdict
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        mymap1 = defaultdict(int)
        mymap2 = defaultdict(int)
        n = len(s1)
        m = len(s2)
        if n > m :
            return False
        for c in s1:
            mymap1[c] += 1
        j = 0
        for i in range(m):
            mymap2[s2[i]] += 1
            if i - j + 1 > n:
                mymap2[s2[j]] -= 1
                if mymap2[s2[j]] == 0:
                    del mymap2[s2[j]]
                j += 1
            if mymap1 == mymap2:
                return True
        return False

                      
                