import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        h = []
        n = len(nums)
        for c in nums:
            heapq.heappush(h,c)
            if len(h) > k:
                heapq.heappop(h)
        return h[0]
