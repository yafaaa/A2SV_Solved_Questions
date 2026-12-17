"""
# Definition for a Node.
class Node:
    def __init__(self, val, prev, next, child):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        def fun(curr):
            nxt = curr.next
            kid = curr.child
            curr.next = kid
            kid.prev = curr
            while kid:
                if kid.child:
                    kid = fun(kid)
                if not kid.next:
                    break
                kid = kid.next
            kid.next = nxt
            if nxt:
                nxt.prev = kid
            curr.child = None
            return kid

        curr = head
        while curr:
            if curr.child:
                fun(curr)
            curr = curr.next
        return head