class TimeMap:

    def __init__(self):
        self.map = {}
        
    def find(self,thelist,target):
        n = len(thelist)
        l = 0
        r = n
        while r > l:
            m =(l+r)//2
            if target >= thelist[m][0]:
                l = m+1
            else:
                r = m
        return l - 1 
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.map:
            self.map[key] = [[0, ""]]
        self.map[key].append([timestamp,value]) 

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.map:
            return ""
        lst = self.map[key]
        return lst[self.find(lst,timestamp)][1]
