# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNodes(self, head: ListNode | None) -> ListNode | None:
        
        def rev(head):
            prev = None
            curr = head
            while curr:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            return prev
        
        rhead = rev(head)
        
        dummy = ListNode(0)
        curr = dummy
        while rhead:
            if rhead.val >= curr.val:
                curr.next = rhead
                curr = curr.next
            else:
                curr.next = None
            rhead = rhead.next
        return rev(dummy.next)
            

            

        

        
