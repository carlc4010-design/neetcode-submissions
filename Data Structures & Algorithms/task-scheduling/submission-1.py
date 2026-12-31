from collections import deque
from collections import defaultdict
class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        #idle: pfix+(k-1)*(n+1)
        #items: total = len(tasks)
        mymap = defaultdict(int)
        for c in tasks:
            mymap[c] += 1
        items = len(tasks)
        k = max(mymap.values())
        pfix = 0
        for c in mymap:
            if mymap[c] == k:
                pfix += 1
        return max(pfix+(k-1)*(n+1),items) 