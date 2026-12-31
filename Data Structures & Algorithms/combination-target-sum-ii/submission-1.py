class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res= []
        path= []
        n = len(candidates)
        candidates.sort()

        def bt(count,start,path):
            if count == target:
                res.append(path[:])
                return
            if count > target:
                return
            for i in range(start,n):
                if i > start and candidates[i]==candidates[i-1]:
                    continue
                path.append(candidates[i])
                bt(count+candidates[i],i+1,path)
                path.pop()
        bt(0,0,path)
        return res