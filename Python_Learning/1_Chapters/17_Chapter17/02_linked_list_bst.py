class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

head = Node(10)
head.next = Node(20)
head.next.next = Node(30)

curr = head
while curr:
    print(curr.val, end=" -> ")
    curr = curr.next
print("None")
