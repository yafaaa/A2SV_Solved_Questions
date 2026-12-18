# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        pt1 = list1
        pt2 = list2
        dummy = ListNode()
        curr = dummy
        while pt1 and pt2:
            if pt1.val <= pt2.val:
                curr.next = pt1
                pt1 = pt1.next
            else:
                curr.next = pt2
                pt2 = pt2.next
            curr = curr.next 
        if not pt1:
            curr.next = pt2
        if not pt2:
            curr.next = pt1
        return dummy.next