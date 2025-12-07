def dijkstra(graph, start):
    all_vertices = set(graph.keys())
    for u in graph:
        for v, _ in graph[u]:
            all_vertices.add(v)

    dist = {}
    for v in all_vertices:
        dist[v] = float('inf')
    dist[start] = 0

    unvisited = set(all_vertices)

    while unvisited:
        current = None
        min_dist = float('inf')
        for v in unvisited:
            if dist[v] < min_dist:
                min_dist = dist[v]
                current = v

        if current is None:
            break

        unvisited.remove(current)

        if current in graph:
            for neighbor, weight in graph[current]:
                new_dist = dist[current] + weight
                if new_dist < dist[neighbor]:
                    dist[neighbor] = new_dist

    return dist

graph = {
    1: [(2, 1), (4, 6), (6, 11)],
    2: [(1, 1), (3, 5), (4, 5), (5, 13)],
    3: [(2, 5), (5, 1), (8, 19)],
    4: [(1, 6), (2, 5), (5, 3), (6, 2), (7, 8)],
    5: [(2, 13), (3, 1), (4, 3), (8, 12)],
    6: [(1, 11), (4, 2), (7, 3)],
    7: [(4, 8), (6, 3), (8, 1)],
    8: [(3, 19), (5, 12), (7, 1)]
}

result = dict(sorted(dijkstra(graph, 1).items()))
print(result)
