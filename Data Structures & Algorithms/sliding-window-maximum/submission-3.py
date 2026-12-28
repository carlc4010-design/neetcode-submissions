from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        res = []
        n = len(nums)
        if n < k:
            res.append(max(nums))
            return res
        j = 0
        for i in range(n):
            while q and q[-1] < nums[i]:
                q.pop()
            q.append(nums[i])
            if i - j + 1 > k:
                if nums[j] == q[0]:
                    q.popleft()
                j += 1
            if i - j + 1 == k :
                res.append(q[0])
        return res