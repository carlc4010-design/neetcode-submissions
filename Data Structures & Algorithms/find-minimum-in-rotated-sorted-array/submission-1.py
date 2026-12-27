class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        r = n  - 1 
        l = 0
        while r >= l:
            m = (r+l)//2
            if nums[r] >= nums[l]:
                return nums[l]
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
            
        
            
                
        