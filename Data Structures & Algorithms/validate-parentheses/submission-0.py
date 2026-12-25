class Solution:
    def isValid(self, s: str) -> bool:
        parentheses = {"[":"]","(":")","{":"}"}  
        mystack = []
        for c in s:
            if c in "([{":
                mystack.append(parentheses[c])
            else:
                if not mystack:
                    return False
                k = mystack.pop()      
                if k != c:
                    return False
        if mystack :
            return False
        return True