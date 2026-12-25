class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        mystack = []
        for c in tokens:
            if c not in "+-*/":
                 mystack.append(int(c))
                 continue
            b = mystack.pop()
            a = mystack.pop()
            if c == "+":
                mystack.append(a + b)
            elif c == "-":
                mystack.append(a - b)
            elif c == "*":
                mystack.append(a * b)
            elif c == "/":
                mystack.append(int(a / b))
        return mystack[-1]
