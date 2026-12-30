import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        h = []
        n = len(nums)
        m = n - k+ 1
        for c in nums:
            heapq.heappush(h,-c)
            if len(h) > m:
                heapq.heappop(h)
        return - h[0]
