# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        point1 = list1
        point2 = list2
        node = ListNode(0)
        dummy = node
        while point1 and point2:
            if point1.val < point2.val:
                node.next = ListNode(point1.val)
                point1 = point1.next
            else:
                node.next = ListNode(point2.val)
                point2 = point2.next
            node = node.next
        
        while point1:
            node.next = ListNode(point1.val)
            node = node.next
            point1 = point1.next
        while point2:
            node.next = ListNode(point2.val)
            node = node.next
            point2 = point2.next
        return dummy.next
        

            
