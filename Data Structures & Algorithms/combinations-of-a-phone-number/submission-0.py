class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        mymap = {
        "2":"abc",
        "3":"def",
        "4":"ghi",
        "5":"jkl",
        "6":"mno",
        "7":"pqrs",
        "8":"tuv",
        "9":"wxyz"}
        path = []
        res = []
        if not digits:
            return []
        def bt(i):
            if len(path) == len(digits):
                res.append("".join(path))
                return
            for c in mymap[digits[i]]:
                path.append(c)
                bt(i+1)
                path.pop()
        bt(0)
        return res 