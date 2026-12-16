# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
        seen = set(nums)
        dummy = ListNode()
        curr = dummy
        while head:
            if head.val in seen:
                curr.next = None
            else:
                curr.next = head
                curr = curr.next
            head = head.next
        return dummy.next
                
