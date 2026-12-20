# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        point = dummy
        while list1 and list2:
            if list1.val  <= list2.val:
                point.next = ListNode(list1.val)
                list1 = list1.next
                point = point.next
            else:
                point.next = ListNode(list2.val)
                list2 = list2.next
                point = point.next
        if list1:
            point.next = list1
        else:
            point.next = list2
        return dummy.next