from math import ceil
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def eat(n):
            count = 0
            for c in piles:
                count += ceil(c/n)
            return count
        k = max(piles)
        l = 1
        r = k 
        while r >= l:
            m = (l+r)//2
            if  h < eat(m):
                l = m+1
            else:
                r = m-1
        return l  