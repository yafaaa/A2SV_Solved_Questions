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
        
        def dfs(curr):
            tail = curr
            while curr:
                nxt = curr.next
                if curr.child:
                    kid = curr.child
                    kid_tail = dfs(kid)
                    #link curr to child
                    curr.next = kid
                    kid.prev = curr
                    curr.child = None
                    #link kid_tail to nxt
                    kid_tail.next = nxt
                    if nxt:
                        nxt.prev = kid_tail
                    tail = kid_tail
                else:
                    tail = curr

                curr = nxt
            return tail
        dfs(head)
        return head

                