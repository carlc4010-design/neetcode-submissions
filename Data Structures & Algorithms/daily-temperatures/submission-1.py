class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # mystack = []
        # n = len(temperatures)
        # res = [0]*n
        # for i in range(n):
        #     while mystack and temperatures[i] > temperatures[mystack[-1]]:
        #         k = mystack.pop()
        #         res[k] = i - k 
        #     mystack.append(i)
        # return res
        
        n = len(temperatures)
        res = [0]*n
        for i in range(n-2,-1,-1):
            j = i+1
            while j <= n-1 and temperatures[j] <= temperatures[i]:
                if res[j] == 0:
                    break
                j += res[j]
            if j <= n-1 and temperatures[j] > temperatures[i]:
                res[i] += j - i
        return res
            