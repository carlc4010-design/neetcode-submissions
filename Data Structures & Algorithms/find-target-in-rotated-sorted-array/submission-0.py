class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l,r= 0,n-1
       
        while r >= l:
            m = (l+r)//2
            if nums[m] > nums[-1]:
                l = m+1
            else: 
                r = m-1
        
        if target <= nums[-1]:r = n
        else:l,r = 0,l

        while r > l:
            m = (l+r)//2
            if target > nums[m]:
                l = m+1
            else: 
                r = m
        return  l if nums[l] == target else -1


        
