class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        #step1: add into it
        # find the right position
        res = []
        newL,newR = newInterval[0],newInterval[1]
        added = False
        if newInterval and intervals and newL < intervals[0][0]:
            res.append(newInterval)
            added = True
        elif intervals:
            res.append(intervals[0])
        for l,r in intervals:
            if l >= newL and added == False:
                if newL <= res[-1][1]:
                    res[-1][1] = max(newR,res[-1][1])
                else:
                    res.append(newInterval)
                added = True
            if l <= res[-1][1]:
                res[-1][1] = max(r,res[-1][1])
            else:
                res.append([l,r])    
            
        if added == False:
            if res and newL <= res[-1][1]:
                res[-1][1] = max(newR,res[-1][1])
            else:
                res.append(newInterval)
        return res


            