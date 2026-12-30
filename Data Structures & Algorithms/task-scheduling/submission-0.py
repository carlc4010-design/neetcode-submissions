import heapq
from collections import deque 
from collections import defaultdict 
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        h = []
        q = deque()
        count = 0
        box = defaultdict(int)
        for c in tasks: 
            box[c] +=1
        for c in box:
            freq = box[c]
            heapq.heappush(h,-freq)
        idle = n
        while h or q:
            while idle >= 0 and h:    
                freq = heapq.heappop(h) 
                count += 1
                idle  -= 1  
                freq += 1
                if freq < 0:
                    q.append(freq)
            if q:
                count += idle+1
            idle = n                    
            while q:
                heapq.heappush(h,q.popleft())
        return count