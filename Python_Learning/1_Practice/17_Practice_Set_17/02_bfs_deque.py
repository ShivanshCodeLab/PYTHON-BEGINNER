# Question: Perform Breadth-First Search (BFS) on a graph represented as an adjacency dict.
from collections import deque

graph = {0: [1, 2], 1: [3], 2: [3, 4], 3: [], 4: []}
visited = {0}
q = deque([0])

while q:
    node = q.popleft()
    print(node, end=" ")
    for nxt in graph[node]:
        if nxt not in visited:
            visited.add(nxt)
            q.append(nxt)
print()
