import heapq

from numpy import rint
def ucs(graph, start, goal):

    priority_queue = [(0, start)]
    visited = set()

    while priority_queue:

        cost, node = heapq.heappop(priority_queue)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            return cost

        for neighbor, weight in graph[node]:

            if neighbor not in visited:
                heapq.heappush(
                    priority_queue,
                    (cost + weight, neighbor)
                )

    return None
graph = {
    'S': [('A', 2), ('B', 5)],
    'A': [('B', 1), ('G', 7)],
    'B': [('A',1 ), ('G',3 )],
    'G': []
}
print(ucs(graph, 'S', 'G'))