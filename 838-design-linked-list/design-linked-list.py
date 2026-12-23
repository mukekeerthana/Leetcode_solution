class Node:
    def __init__(self, val=0, next=None): self.val, self.next = val, next
class MyLinkedList:
    def __init__(self): self.head, self.size = Node(), 0
    def _prev(self, index):
        cur = self.head
        for _ in range(index): cur = cur.next
        return cur
    def get(self, index): return self._prev(index).next.val if 0 <= index < self.size else -1
    def addAtHead(self, val): self.addAtIndex(0, val)
    def addAtTail(self, val): self.addAtIndex(self.size, val)
    def addAtIndex(self, index, val):
        if index > self.size: return
        index = max(0, index)
        prev = self._prev(index)
        prev.next = Node(val, prev.next)
        self.size += 1
    def deleteAtIndex(self, index):
        if index < 0 or index >= self.size: return
        prev = self._prev(index)
        prev.next = prev.next.next
        self.size -= 1