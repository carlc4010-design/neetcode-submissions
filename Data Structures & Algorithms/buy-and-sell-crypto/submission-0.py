class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        mymax= 0
        l = 0
        r = 0
        while r<n-1:
            if prices[r] < prices[l]:
                l = r
                r += 1
            else:
                r += 1
            mymax = max(prices[r] - prices[l],mymax)
        return mymax
