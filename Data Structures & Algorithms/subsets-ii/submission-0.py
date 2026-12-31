class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        path = []
        res = []
        n = len(nums)
        def bt(start):
            res.append(path[:])
            for i in range(start,n):
                if i > start and nums[i] == nums[i-1]:
                    continue
                path.append(nums[i])
                bt(i+1)
                path.pop()
        bt(0)
        return res