class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def path_sum(root, target):
    result = []

    def find_path(node, total, path):
        if node is None:
            return

        path = path + [node.data]
        total += node.data

        # Check the sum when we reach a leaf node
        if node.left is None and node.right is None:
            if total == target:
                result.append(path)
            return

        find_path(node.left, total, path)
        find_path(node.right, total, path)

    find_path(root, 0, [])
    return result


# Create the given binary tree
root = Node(5)
root.left = Node(4)
root.right = Node(8)

root.left.left = Node(11)
root.left.left.left = Node(7)
root.left.left.right = Node(2)

root.right.left = Node(13)
root.right.right = Node(4)
root.right.right.left = Node(5)
root.right.right.right = Node(1)

target = int(input("\nEnter the target sum: "))
print("\nPossible paths:", path_sum(root, target))
print("\n")