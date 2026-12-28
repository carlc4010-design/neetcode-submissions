from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mymap = defaultdict(int)
        most = 0
        bestlen = 0
        l = 0
        n = len(s)
        for r in range(n):
            mymap[s[r]] += 1
            most = max(most,mymap[s[r]])
            while  r - l + 1 > most + k:
                mymap[s[l]] -= 1
                l += 1   
            bestlen = max(bestlen,r-l+1)
        return bestlen