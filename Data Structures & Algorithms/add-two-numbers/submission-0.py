# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        out = ListNode()
        carry = 0
        curr1, curr2, curr3 = l1, l2, out

        while curr1 or curr2:
            total = carry
            if curr1:
                total += curr1.val
                curr1 = curr1.next
            if curr2:
                total += curr2.val
                curr2 = curr2.next
            curr3.val = total % 10
            carry = total // 10
            if curr1 or curr2 or carry:
                curr3.next = ListNode()
                curr3 = curr3.next

        if carry:
            curr3.val = carry
        
        return out
