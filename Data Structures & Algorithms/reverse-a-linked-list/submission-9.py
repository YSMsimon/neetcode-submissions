# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        ls = []
        node = head
        while node:
            ls.append(node.val)
            node = node.next
        if not ls:
            return None
        head = ListNode(ls[-1])
        node = head
        for i in range(len(ls) - 2, -1, -1):
            node.next = ListNode(ls[i])
            node = node.next
        return head
        