class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        mystack = []
        n = len(tokens)
        for c in tokens:
            a,b = 0,0
            if c == "+":                   
                b = mystack.pop()
                a = mystack.pop()
                mystack.append(a+b)
            elif c == "-":
                b = mystack.pop()
                a = mystack.pop()
                mystack.append(a-b)
            elif c== "*":
                b = mystack.pop()
                a = mystack.pop()
                mystack.append(a*b)
            elif c == "/":
                b = mystack.pop()
                a = mystack.pop()
                mystack.append(int(a/b))
            else:
                mystack.append(int(c))
        return mystack[-1] 