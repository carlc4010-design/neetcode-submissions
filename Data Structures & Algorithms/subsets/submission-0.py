class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        path = []
        res = []
        def bt(start,path):
            res.append(path[:])
            if start >= len(nums):
                #res.append(path[:])
                return
            for i in range(start,len(nums)):
                path.append(nums[i])
                bt(i+1,path)
                path.pop()
        bt(0,path)
        return res
            


                
            
