def shortest_paths_dp(graph, start):
    vertices = set(graph.keys())
    for u in graph:
        for v, _ in graph[u]:
            vertices.add(v)
    vertices = list(vertices)

    dist = {}
    for v in vertices:
        dist[v] = float('inf')
    dist[start] = 0

    n = len(vertices)
    for _ in range(n - 1):
        updated = False
        for u in graph:
            if dist[u] == float('inf'):
                continue
            for v, weight in graph[u]:
                new_dist = dist[u] + weight
                if new_dist < dist[v]:
                    dist[v] = new_dist
                    updated = True
        if not updated:
            break

    return dist

graph = {
    1: [(2, 8), (5, 11)],
    2: [(3, 15), (6, 9)],
    3: [(4, 2), (6, 1)],
    4: [(7, 6)],
    5: [(6, 10)],
    6: [(3, 11), (7, 3)],
    7: [(4, 1)]
}

print(dict(sorted(shortest_paths_dp(graph, 1).items())))