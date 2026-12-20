# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        node = head
        ls = []
        while node:
            ls.append(node.val)
            node = node.next
        left = 0
        right = len(ls) - 1 
        while left < right:
            ls[left], ls[right] = ls[right], ls[left]
            left += 1
            right -= 1
        if not ls:
            return None
        node = ListNode(ls[0])
        head = node
        
        for i in range(1, len(ls)):
            node.next = ListNode(ls[i])
            node = node.next
        return head
