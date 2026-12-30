import heapq
import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        n = len(points)
        h = []
        for x,y in points:
            dis = math.sqrt(x**2 + y**2)
            heapq.heappush(h,(-dis,x,y))
            if len(h)>k: heapq.heappop(h)
        res = [(x,y) for c,x,y in h] 
        return res