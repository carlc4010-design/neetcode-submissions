class MinStack:

    def __init__(self):
        self.mystack = [] 
        self.mymin = []
    def push(self, val: int) -> None:
        self.mystack.append(val)
        if not self.mymin or self.mymin[-1] > val:
            self.mymin.append(val)
        else:
            self.mymin.append(self.mymin[-1] )
    def pop(self) -> None:
        del self.mystack[-1]
        del self.mymin[-1]
    def top(self) -> int:
        return self.mystack[-1]

    def getMin(self) -> int:
        return self.mymin[-1] 
