from collections import deque


def can_finish(numCourses, prerequisites):
    graph = [[] for _ in range(numCourses)]
    indegree = [0] * numCourses

    # Store course dependencies
    for a, b in prerequisites:
        graph[b].append(a)
        indegree[a] += 1

    # Start with courses having no prerequisites
    queue = deque()

    for i in range(numCourses):
        if indegree[i] == 0:
            queue.append(i)

    completed = 0

    while queue:
        course = queue.popleft()
        completed += 1

        for next_course in graph[course]:
            indegree[next_course] -= 1

            if indegree[next_course] == 0:
                queue.append(next_course)

    return completed == numCourses


numCourses = 2
prerequisites = [[1, 0]]

print("\n")
print(can_finish(numCourses, prerequisites))
print("\n")