from collections import deque
graph = {
    "A": ["B", "C"],
    "B": ["D", "E", "F"],
    "C": ["G", "H", "I"],
    "D": ["J", "K", "L", "M"],
    "E": ["N"],
    "F": ["O"],
    "G": ["P", "Q"],
    "H": ["R"],
    "I": ["S"],
    "J": [],
    "K": [],
    "L": [],
    "M": ["U"],
    "N": [],
    "O": ["V"],
    "P": [],
    "Q": [],
    "R": ["S"],
    "S": ["T"],
    "T": ["V"],
    "U": ["W","V"],
    "V": [],
    "W": ["X","Y","Z"],
    "X": [],
    "Y": [],
    "Z": []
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
print(bfs(graph, "A", "Z" ))