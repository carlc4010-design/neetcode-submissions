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
        dummy = ListNode()
        dummy.next = head
        pre_tail = dummy
        nexthead = head
#---》循环直到不够k：pre的尾巴 要接下一个top。然后现在的tail 变成下一次pre tail 
        while count >= k:
            top,tail,nexthead = f(nexthead,k,False)
            pre_tail.next = top
            pre_tail = tail
            count -= k
#-----不够的接上
        pre_tail.next = nexthead    
        return dummy.next