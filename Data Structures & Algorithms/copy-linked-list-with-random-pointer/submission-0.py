"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dummy = Node(0)
        #step1:
        # old1 -> old2->old3->old4
        # new1 -> new2->new3->new4
        # step2
        # old1  old2  old3  old4  
        #  |   /  |  /   |  /  |
        # new1   new2  new3  new4    
        cur = dummy
        start = head
        old = head
        if not head:
            return None
        while start:
            new = Node(start.val,None)
            cur.next = new
            cur = cur.next
            start = start.next
        cur = dummy.next
        while cur:
            next_cur = cur.next 
            cur.next = old.next
            old.next = cur
            old = cur.next
            cur = next_cur
        cur = dummy.next
        start = head
        while start:
            cur = start.next
            if start.random:
                cur.random = start.random.next
            start = cur.next
        old = head
        cur = dummy.next
        while old:
            old.next = cur.next
            old = old.next
            if old:
                cur.next = old.next
            cur = cur.next
        return dummy.next
        