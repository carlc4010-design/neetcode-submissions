class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals,key = lambda x: x[1])
        res = [intervals[0]]
        for l,r in intervals:
            if l >= res[-1][1]:
                res.append([l,r])
        return len(intervals) - len(res)

    