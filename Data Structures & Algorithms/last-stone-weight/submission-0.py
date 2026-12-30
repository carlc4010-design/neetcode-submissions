import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-c for c in stones]
        heapq.heapify(stones)
        while len(stones) >= 2:
            first  =  heapq.heappop(stones)
            second =  heapq.heappop(stones)
            if first != second:
               heapq.heappush(stones,-(abs(first-second))) 
        if len(stones) == 1:
            return -stones[0]
        else:
            return 0

