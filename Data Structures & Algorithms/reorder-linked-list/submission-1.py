# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        tail = slow.next
        slow.next = None

        # reverse 2nd list's order:
        curr = tail
        prev = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        head2 = prev

        #combine both lists
        curr, curr2 = head, head2
        
        while curr and curr2:
            temp = curr.next
            curr.next = curr2
            curr = curr2
            curr2 = temp



