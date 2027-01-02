class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        def merge(res,left,right):
                if res and res[-1][1] >= left:
                    res[-1][1] = max(res[-1][1],right)
                else:
                    res.append([left,right]) 
        res = []
        newL,newR = newInterval[0],newInterval[1]
        added = False
        if newInterval and intervals and newL < intervals[0][0]:
            res.append(newInterval)
            added = True
        elif intervals:
            res.append(intervals[0])
        for l,r in intervals:
            if l >= newL and added== False:
                merge(res,newL,newR)
                added = True
            merge(res,l,r)
        if added == False:
            merge(res,newL,newR)
        return res