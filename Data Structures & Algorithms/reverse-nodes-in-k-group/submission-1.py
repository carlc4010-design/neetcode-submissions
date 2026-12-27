# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        
        #1 find if right part need to reversed: m - k >= k --->True
        count = 0
        cur = head
        while cur:
            cur = cur.next
            count += 1
        reverse = True if count >= 2*k else False
        # function: reverse k lined list
        def f(head,k,back):
            pre = None
            cur = head
            second = head
            if not back:
                for i in range(k):
                    second = second.next
            while k > 0 and cur:
                post = cur.next
                cur.next = pre
                pre = cur 
                cur = post
                k-=1
            return pre, head, second
        if count < k :
            return head
        top,tail,nexthead = f(head,k,False)
        cur = top
        pre_tail = tail
     
        count -= k
        while count >= k:
            top,tail,nexthead = f(nexthead,k,False)
            pre_tail.next = top
            pre_tail = tail
            count -= k
        pre_tail.next = nexthead    
        return cur
