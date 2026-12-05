# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # sol 1
        # visited = set()
        # curr = head 
        # while curr:
        #     if curr not in visited:
        #         visited.add(curr)
        #         curr = curr.next
        #     else:
        #         return True
        # return False
        
        #sol 2
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False
