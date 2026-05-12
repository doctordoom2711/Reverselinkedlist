class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        node = Node(data)
        if not self.head:
            self.head = node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = node

    def reverse(self):
        prev = None
        curr = self.head
        while curr:
            next_node = curr.next  # save next
            curr.next = prev       # reverse pointer
            prev = curr            # move prev forward
            curr = next_node       # move curr forward
        self.head = prev

    def display(self):
        curr = self.head
        while curr:
            print(curr.data, end=" -> " if curr.next else " -> NULL\n")
            curr = curr.next

ll = LinkedList()
for val in [1, 2, 3, 4, 5]:
    ll.append(val)

print("Original: ", end="")
ll.display()

ll.reverse()

print("Reversed: ", end="")
ll.display()