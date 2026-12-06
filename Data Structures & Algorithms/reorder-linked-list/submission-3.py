# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # find mid
        s = f = head
        while f and f.next:
            s = s.next
            f = f.next.next
        
        # rev second half
        prev = None
        curr = s
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        # combine
        c1, c2 = head, prev
        while c1:
            temp = c1.next
            c1.next = c2
            c1 = c2
            c2 = temp
        
        
        
            



        