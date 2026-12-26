from collections import deque
class Node():
    def __init__(self):
        self.val = 0
        self.next = None
        self.pre = None
        
class LRUCache:
    def __init__(self, capacity: int):
        self.mymap = {}
        self.node = Node()
        self.capacity = capacity
        self.tail = self.node
        self.count = 0
    def get(self, key: int) -> int:
        new = Node()
        new.key = key
        if key not in self.mymap:
            return -1
        else:
            a = self.mymap[key]
            if a.next:
                a.pre.next = a.next
                a.next.pre = a.pre
                self.tail.next = a
                a.pre = self.tail
                a.next = None
                self.tail = a
            return a.val
        return -1 if key not in self.mymap else self.mymap[key].val  
    def put(self, key: int, value: int) -> None:
        new = Node()
        new.key = key
        new.val = value 
        if key in self.mymap:
            a = self.mymap[key].pre
            b = None
            if self.mymap[key].next:
                b = self.mymap[key].next
                b.pre = a
            else: 
                self.tail = a
            a.next = b 
            self.count -= 1
        self.tail.next = new 
        new.pre = self.tail
        self.tail = new
        self.count+=1
        self.mymap[key] = new
        self.tail = new
        if self.count > self.capacity:
            a = self.node.next
            a.pre.next = a.next
            if a.next:
                a.next.pre = a.pre 
            
            del self.mymap[a.key]
            if  self.tail== a:
                self.tail = self.node
            
            self.count -=1