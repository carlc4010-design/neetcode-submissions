import heapq
class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.nums = nums 
        self.h = []
        for c in nums:
            heapq.heappush(self.h,c)
            if len(self.h) > self.k:
                heapq.heappop(self.h)

    def add(self, val: int) -> int:
        self.nums.append(val)
        heapq.heappush(self.h,val)
        if len(self.h) > self.k:
                heapq.heappop(self.h)
        return  self.h[0]