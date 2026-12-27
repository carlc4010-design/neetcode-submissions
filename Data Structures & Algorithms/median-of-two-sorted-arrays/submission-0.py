from math import inf
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
     #---> step1:m = len(nums1) n = len(num2) total = m+n
     #---> step2: total %2  even or odd
     #---> helf: even: total//2 odd: (total+1)//2 
        m = len(nums1)
        n = len(nums2)
        if m > n:
            nums1,nums2 = nums2,nums1
            m,n = n,m
        total = m+n
        even = True if total%2 == 0 else False
        l = -1  
        r = m - 1
        half= (total+1)//2
        while r >= l:
            M = (l+r)//2
            if  M >= 0:
                pre1 = nums1[M]
            else:
                pre1 = -inf
            if M+1 < m:
                post1 = nums1[M + 1]
            else:
                post1 = inf
            if half - (M+1) - 1 >= 0:
                pre2 = nums2[half - (M+1) - 1] 
            else:
                pre2 = -inf
            if half - (M+1) < n:
                post2 = nums2[half - (M+1)]
            else:
                post2 = inf

            if post2 >= pre1 and post1 >=pre2:
                if even:
                    res = (max(pre1,pre2)+min(post1,post2))/2  
                else:
                    res= max(pre1,pre2)
                return res

            if  pre2 > post1:
                l = M+1
            else:
                r = M-1         
