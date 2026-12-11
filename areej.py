from collections import deque


graph={
    "start": ["corridor 1","corridor 2"],
    "corridor 1": ["room 1","room 2"],
    "corridor 2": ["patient"],
    "room 1": [],
    "room 2": [],
    "patient": []
}
def bfs(graph, start, patient):
    frontier = deque([[start]])
    visited = {start}
    while frontier:
        path = frontier.popleft()
        node = path[-1]
        if node == patient:
            return path
        for nxt in graph[node]:
            if nxt not in visited:
                visited.add(nxt)
                frontier.append(path + [nxt])
    return None



print(bfs(graph, "start", "corridor 1","patient"))