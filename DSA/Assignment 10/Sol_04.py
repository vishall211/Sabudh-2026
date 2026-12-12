from collections import deque
import sys

sys.setrecursionlimit(10000)


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def build_tree(preorder, inorder):
    positions = {val: i for i, val in enumerate(inorder)}
    index = 0

    def build(start, end):
        nonlocal index

        if start > end:
            return None

        # Pick the next root from preorder
        root = Node(preorder[index])
        index += 1

        mid = positions[root.data]

        root.left = build(start, mid - 1)
        root.right = build(mid + 1, end)

        return root

    return build(0, len(inorder) - 1)


# Convert the tree into a list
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


preorder = [3, 9, 20, 15, 7]
inorder = [9, 3, 15, 20, 7]

root = build_tree(preorder, inorder)
print(tree_to_list(root))