class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        #left : find first smaller then x -->l
        #right: fird first smaller then x -->r
        #mymax = max(mymax,(r-l-1)*heights[x])
        #how to find: monotonic stack:
        n = len(heights)
        left = [0]  * n
        right= [0]  * n
        mystack = []
        mymax = 0
        if not heights:
            return 0
        elif n == 1:
            return heights[0]
        #   
        # 1 0 1 0
        
        for i in range(n):
            while mystack and heights[i] < heights[mystack[-1]]:
                k = mystack.pop()
                right[k] = i - k
            if not mystack or heights[i] >= heights[mystack[-1]]: 
                mystack.append(i)
        mystack = []
        #   0 1 3     
        # 0 0 1 0
        # 0 1 2 3   
        
        for i in range(n-1,-1,-1):
            while mystack and heights[i] < heights[mystack[-1]]:
                k = mystack.pop()
                left[k] =  k - i
            if not mystack or heights[i] >= heights[mystack[-1]]: 
                mystack.append(i)
        
        res = [0] * n
        for i in range(n):
            r = right[i] if right[i] != 0 else (n - i)
            l = left[i]  if left[i] !=  0 else i +1
            mymax = max(mymax,(r + l - 1) * heights[i])  
        return mymax


