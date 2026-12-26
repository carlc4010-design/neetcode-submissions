# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        half = head
        fast = head
        while fast and fast.next:
            fast = fast.next.next
            half =  half.next
        pre = None
        cur = half
       
        while cur:
            post = cur.next
            cur.next = pre
            pre = cur
            cur = post
        end = pre
        cur = head

        half.next = None
        while True:
            tmp1 = cur.next
            cur.next = end
            cur = tmp1
            if tmp1 == half:
                break
            tmp2 = end.next
            end.next = cur
            end= tmp2 
            if tmp2 == half:
                break
