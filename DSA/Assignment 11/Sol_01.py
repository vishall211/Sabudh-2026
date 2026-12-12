class Node:
    def __init__(self, val):
        self.val = val
        self.neighbors = []


def clone_graph(node):
    visited = {}

    def clone(node):
        if node is None:
            return None

        if node in visited:
            return visited[node]

        # Create a copy of the current node
        copy = Node(node.val)
        visited[node] = copy

        for neighbor in node.neighbors:
            copy.neighbors.append(clone(neighbor))

        return copy

    return clone(node)


# Create the graph from the adjacency list
adjList = [[2, 4], [1, 3], [2, 4], [1, 3]]
nodes = [Node(i + 1) for i in range(len(adjList))]

for i in range(len(adjList)):
    for neighbor in adjList[i]:
        nodes[i].neighbors.append(nodes[neighbor - 1])

root = clone_graph(nodes[0] if nodes else None)

# Convert the cloned graph into an adjacency list
result = [[] for _ in adjList]
visited = set()


def display(node):
    if node is None or node in visited:
        return

    visited.add(node)
    result[node.val - 1] = [n.val for n in node.neighbors]

    for neighbor in node.neighbors:
        display(neighbor)


display(root)

print("\nOriginal graph:", adjList)
print("Cloned graph:", result)
print("\n")