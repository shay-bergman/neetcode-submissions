class MyCircularQueue:

    def __init__(self, k: int):
        self.k = k
        self.ring = [-1] * self.k
        self.s = self.e = k - 1
        
    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        self.ring[self.e] = value
        self.e = (self.e - 1) % self.k
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        self.ring[self.s] = -1
        self.s = (self.s - 1) % self.k
        return True
        
    def Front(self) -> int:
        if self.isEmpty():
            return -1
        return self.ring[self.s]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        return self.ring[(self.e + 1) % self.k]

    def isEmpty(self) -> bool:
        return self.s == self.e and self.ring[0] == -1

    def isFull(self) -> bool:
        return self.s == self.e and self.ring[0] != -1
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()