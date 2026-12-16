from collections import deque
graph = {
    "A": ["B", "C"],
    "B": ["G", "F"],
    "C": ["E", "D"],
    "D": ["J"],
    "E": ["I"],
    "F": ["K"],
    "G": ["H"],
    "H": [],
    "I": [],
    "J": [],
    "K": ["L"],
    "L": ["M"]
}
def bfs(graph, start, goal):
    frontier = deque([[start]])
    visited = {start}

    while frontier:
        path = frontier.popleft()
        node = path[-1]

        if node == goal:
            return path

        for nxt in graph[node]:
            if nxt not in visited:
                visited.add(nxt)
                frontier.append(path + [nxt])

    return None

print(bfs(graph, "A", "M"))