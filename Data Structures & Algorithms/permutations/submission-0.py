class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        path = []
        res = []
        n = len(nums)
        used = [False] * n
        def bt():
            nonlocal used
            if len(path) == n:
                res.append(path[:])
                return
            for i in range(n):
                if used[i] == False:
                    path.append(nums[i])
                    used[i] = True
                    bt()
                    path.pop()
                    used[i] = False
        bt()
        return res