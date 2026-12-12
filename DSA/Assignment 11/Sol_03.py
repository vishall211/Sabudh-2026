from collections import deque


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def zigzag_traversal(root):
    if root is None:
        return []

    result = []
    queue = deque([root])
    left_to_right = True

    while queue:
        level = []

        for i in range(len(queue)):
            node = queue.popleft()
            level.append(node.data)

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

        # Reverse every alternate level
        if not left_to_right:
            level.reverse()

        result.append(level)
        left_to_right = not left_to_right

    return result


# Create the given binary tree
root = Node(3)
root.left = Node(9)
root.right = Node(20)
root.right.left = Node(15)
root.right.right = Node(7)

print("\n")
print(zigzag_traversal(root))
print("\n")