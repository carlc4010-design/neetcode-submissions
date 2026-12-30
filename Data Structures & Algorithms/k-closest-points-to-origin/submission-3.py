import heapq
import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        mymap = {}
        n = len(points)
        dis = [0] * n
        for i in range(n):
            dis[i] = math.sqrt((points[i][0] - 0)**2 + (points[i][1] - 0)**2)
            if dis[i] not in mymap:
                mymap[dis[i]] = []
            mymap[dis[i]].append(points[i])
        heapq.heapify(dis)
        res = []
        
        while len(res) < k:
            h = heapq.heappop(dis)
            res.append(mymap[h].pop())
        return res