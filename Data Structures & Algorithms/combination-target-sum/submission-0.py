class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        path = []
        def bt(start,count,path):
            
            if count == target:
                res.append(path[:])
                return
            if count > target:
                return
            for i in range(start,len(nums)):
                path.append(nums[i])
                bt(i,count + nums[i],path)
                path.pop()
            return
        bt(0,0,path)
        return res