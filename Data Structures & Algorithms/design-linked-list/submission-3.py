class ListNode():
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

class MyLinkedList:

    def __init__(self):
        self.left, self.right = ListNode(0), ListNode(0)
        self.left.next = self.right
        self.right.prev = self.left

    def get(self, index: int) -> int:
        curr = self.left.next
        while curr and index > 0:
            curr = curr.next
            index -= 1
        if index == 0 and curr and curr != self.right:
            return curr.val
        return -1

    def addAtHead(self, val: int) -> None:
        new_head = ListNode(val)
        new_head.prev = self.left
        old_head = self.left.next
        self.left.next = new_head
        new_head.next = old_head
        old_head.prev = new_head
        
    def addAtTail(self, val: int) -> None:
        new_tail = ListNode(val)
        new_tail.next = self.right
        old_tail = self.right.prev
        self.right.prev = new_tail
        new_tail.prev = old_tail
        old_tail.next = new_tail

    def addAtIndex(self, index: int, val: int) -> None:
        new = ListNode(val)
        curr = self.left.next
        while curr and index > 0:
            curr = curr.next
            index -= 1
        if index == 0 and curr:
            other = curr.prev
            curr.prev = new
            new.next = curr
            new.prev = other 
            other.next = new

    def deleteAtIndex(self, index: int) -> None:
        curr = self.left.next
        while curr and index > 0:
            curr = curr.next
            index -= 1
        if index == 0 and curr and curr != self.right:
            prev = curr.prev
            next = curr.next
            prev.next = next
            next.prev = prev

# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)