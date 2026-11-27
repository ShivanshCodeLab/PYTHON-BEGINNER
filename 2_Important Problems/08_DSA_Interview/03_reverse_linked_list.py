# Question: Reverse a singly linked list iteratively in O(n) time and O(1) space.
class Node:
    def __init__(self, val, nxt=None):
        self.val = val
        self.next = nxt

head = Node(1, Node(2, Node(3, Node(4))))
prev, curr = None, head
while curr:
    nxt = curr.next
    curr.next = prev
    prev = curr
    curr = nxt

while prev:
    print(prev.val, end=" -> ")
    prev = prev.next
print("None")
