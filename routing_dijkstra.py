import heapq
from collections import defaultdict


def dijkstra(nodes, edges, source, target):
    """Greedy Dijkstra: O((V+E) log V), untuk cost non-negatif."""
    graph = defaultdict(list)
    for node in nodes:
        graph[node]
    for u, v, cost in edges:
        graph[u].append((v, cost))

    if source not in graph or target not in graph:
        raise ValueError("Node sumber/tujuan tidak ada dalam dataset.")

    dist = {node: float("inf") for node in graph}
    parent = {}
    dist[source] = 0
    queue = [(0, source)]

    while queue:
        d, u = heapq.heappop(queue)
        if d != dist[u]:
            continue
        if u == target:
            break
        for v, cost in graph[u]:
            nd = d + cost
            if nd < dist[v]:
                dist[v] = nd
                parent[v] = u
                heapq.heappush(queue, (nd, v))

    if dist[target] == float("inf"):
        return dist[target], []
    path, cur = [], target
    while cur != source:
        path.append(cur)
        cur = parent[cur]
    path.append(source)
    return dist[target], path[::-1]
