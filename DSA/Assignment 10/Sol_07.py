class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def rotate_list(head, k):
    if head is None or k == 0:
        return head

    # Find the length and last node
    tail = head
    n = 1

    while tail.next:
        tail = tail.next
        n += 1

    k = k % n

    if k == 0:
        return head

    # Connect the last node to the first node
    tail.next = head

    current = head

    for i in range(k - 1):
        current = current.next

    new_head = current.next
    current.next = None

    return new_head


# Create the linked list
values = list(map(int, input("\nEnter linked list elements: ").split()))
k = int(input("\nEnter the value of k: "))

head = None

for value in reversed(values):
    node = Node(value)
    node.next = head
    head = node

head = rotate_list(head, k)

result = []

while head:
    result.append(str(head.data))
    head = head.next

print("\nRotated linked list:", " -> ".join(result))
print("\n")