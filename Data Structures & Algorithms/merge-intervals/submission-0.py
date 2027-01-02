class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals,key = lambda x:x[0])
        res = [intervals[0]]
        for l,r in intervals:
            if l <= res[-1][1]:
                res[-1][1] = max(res[-1][1],r)
            else:
                res.append([l,r])
        return res