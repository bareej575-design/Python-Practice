import heapq

def a_star(graph, start, goal, h):

frontier = [(h(start), 0, [start])]

visited = {}

while frontier:

f, g, path = heapq.heappop(frontier)

node = path[-1]

if node == goal:

return path, g

if node in visited and visited[node] <= g:

continue

visited[node] = g

for nxt, cost in graph[node]:

new_g = g + cost

new_f = new_g + h(nxt)

heapq.heappush(frontier, (new_f, new_g, path +
[nxt]))

return None, float("inf")graph = {
    'S': [('A', 2), ('B', 5)],
    'A': [('B', 1), ('G', 7)],
    'B': [('A',1 ), ('G',3 )],
    'G': []
}
print(a_star(graph, 'S', 'G', lambda x: 0))
