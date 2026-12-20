# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        st = {}
        node = head
        index = 0
        while node:
            if node in st:
                return True
            st[node] = index
            node = node.next
            index += 1
        
        return False