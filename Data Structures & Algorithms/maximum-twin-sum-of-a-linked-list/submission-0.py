# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        s, f = head, head
        prev = None
        maxSum = head.val
        
        while f and f.next:
            f = f.next.next
            temp = s.next
            s.next = prev
            prev = s
            s = temp
        
        while s:
            maxSum = max(maxSum, s.val + prev.val)
            s = s.next
            prev = prev.next
        
        return maxSum
