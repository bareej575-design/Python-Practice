from collections import deque
graph = {
    "A": ["B", "C"],
    "B": ["E", "F"],
    "C": ["D", "G"],
    "D": ["S", "T", "U"],
    "E": ["J", "K", "L"],
    "F": ["M", "N", "O"],
    "G": ["P", "Q", "R"],
    "H": [],
    "I": [],
    "J": [],
    "K": [],
    "L": ["W"],
    "M": [],
    "N": [],
    "O": [],
    "P": [],
    "Q": [],
    "R": [],
    "S": [],
    "T": [],
    "U": ["V"],
    "V": [],
    "W": []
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

print(bfs(graph, "A", "V"))