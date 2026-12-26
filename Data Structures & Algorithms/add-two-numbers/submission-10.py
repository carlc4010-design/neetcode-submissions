# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        cur1 = l1
        cur2 = l2
        dummy = l1
        tmp = 0
        while l1:
            if not l1.next and (l2 and l2.next):
                l1.next,l2.next = l2.next,l1.next
            if l2:
                k = (l1.val+l2.val+tmp)
                tmp = 0
                l2 = l2.next
            else:
                k = (l1.val+tmp)
                tmp = 0
            if k >= 10:
                tmp = 1
            l1.val = k % 10
            if not l1.next:
                break
            l1 = l1.next
        if tmp == 1:
            l1.next = ListNode(1,None)
        return dummy
        
            


            