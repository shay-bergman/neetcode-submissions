# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        s = f = head
        while f and f.next:
            s = s.next
            f = f.next.next
        
        prev = None
        while s:
            temp = s.next
            s.next = prev
            prev = s
            s = temp
        
        c1, c2 = head, prev

        while c1:
            temp = c1.next
            c1.next = c2
            c1 = c2
            c2 = temp
        