from collections import deque


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def generate_bst(start, end):
    if start > end:
        return [None]

    trees = []

    # Consider each value as the root
    for i in range(start, end + 1):
        left_trees = generate_bst(start, i - 1)
        right_trees = generate_bst(i + 1, end)

        for left in left_trees:
            for right in right_trees:
                root = Node(i)
                root.left = left
                root.right = right
                trees.append(root)

    return trees


# Convert the tree into a list for printing
def tree_to_list(root):
    result = []
    queue = deque([root])

    while queue:
        node = queue.popleft()

        if node is None:
            result.append(None)
        else:
            result.append(node.data)
            queue.append(node.left)
            queue.append(node.right)

    while result and result[-1] is None:
        result.pop()

    return result


n = int(input("\nEnter the number of nodes: "))

trees = generate_bst(1, n)
result = [tree_to_list(tree) for tree in trees]

print("\nUnique BSTs:", result)
print("\n")