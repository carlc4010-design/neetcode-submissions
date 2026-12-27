# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        def merge(a,b):
            dummy = ListNode()
            cur = dummy
            while a and b:
                if a.val < b.val:
                    cur.next = a
                    cur = cur.next
                    a = a.next
                else:
                    cur.next = b
                    cur = cur.next
                    b = b.next
            cur.next = a or b
            return dummy.next
        
        n = len(lists)
        while n > 1:  
            half = (n)//2
            k = n%2
            for i in range(half):
                lists[i] = merge(lists[i], lists[n-i-1])
            n = half+k
        return lists[0]