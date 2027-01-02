class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        #step1: add into it
        # find the right position
        ans = []
        res = []
        newL = newInterval[0]
        added = False
        if newInterval and intervals and newL < intervals[0][0]:
            res.append(newInterval)
            added = True
        elif intervals:
            res.append(intervals[0])
        
        for l,r in intervals:
            if l >= newL and added == False:
                res.append(newInterval)
                added = True
            res.append([l,r])
        if added == False:
            res.append(newInterval)
                     
        #step2: merge interval
        ans = [res[0]]
        for l,r in res:
            if l <= ans[-1][1]:
                ans[-1][1] = max(r,ans[-1][1])
            else:
                ans.append([l,r])
        return ans


            