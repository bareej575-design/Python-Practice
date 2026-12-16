from collections import deque
graph = {
    'A': ['B', 'C'],
    'B': ['G', 'F'],
    'C': ['E', 'D'],
    'D': ['L'],
    'E': ['I'],
    'F': ['J'],
    'G': ['H'],
    'H': [],
    'I': [],
    'J': ['K'],
    'K': ['L'],
    'L': []

}
def dfs(graph, start, goal, path=None):
    path = path or [start]
    if start == goal:
        return path
    for nxt in graph[start]:
        if nxt not in path:
            res = dfs(graph, nxt, goal, path + [nxt])
            if res:
                return res
    return None

print(dfs(graph, 'A', 'L'))