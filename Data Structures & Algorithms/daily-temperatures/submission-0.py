class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        mystack = []
        n = len(temperatures)
        res = [0]*n
        for i in range(n):
            while mystack and temperatures[i] > temperatures[mystack[-1]]:
                k = mystack.pop()
                res[k] = i - k 
            mystack.append(i)
        return res