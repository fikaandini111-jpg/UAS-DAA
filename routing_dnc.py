from collections import defaultdict, deque


def divide_and_conquer_route(nodes, edges, source, target, leaf_size=32):
    """
    Versi pembanding Divide and Conquer:
    simpul dibagi rekursif menjadi wilayah kecil; setiap wilayah diproses
    dengan relaksasi antrean, lalu sisi lintas wilayah diperiksa saat combine.
    Putaran diulang sampai tidak ada jarak yang membaik.
    """
    ordered = sorted(nodes)
    if source not in nodes or target not in nodes:
        raise ValueError("Node sumber/tujuan tidak ada dalam dataset.")

    regions = []
    def divide(part):
        if len(part) <= leaf_size:
            regions.append(part)
            return
        mid = len(part) // 2
        divide(part[:mid])
        divide(part[mid:])
    divide(ordered)

    adjacency = defaultdict(list)
    for u, v, cost in edges:
        adjacency[u].append((v, cost))

    dist = {node: float("inf") for node in ordered}
    parent = {}
    dist[source] = 0.0

    changed = True
    while changed:
        changed = False
        # CONQUER: relaksasi sisi yang berada di wilayah yang sama.
        for region in regions:
            region_set = set(region)
            q = deque([u for u in region if dist[u] < float("inf")])
            in_q = set(q)
            while q:
                u = q.popleft()
                in_q.discard(u)
                for v, cost in adjacency[u]:
                    if v not in region_set:
                        continue
                    nd = dist[u] + cost
                    if nd < dist[v]:
                        dist[v], parent[v] = nd, u
                        changed = True
                        if v not in in_q:
                            q.append(v)
                            in_q.add(v)
        # COMBINE: periksa jalur yang menyeberangi batas wilayah.
        for u, v, cost in edges:
            nd = dist[u] + cost
            if nd < dist[v]:
                dist[v], parent[v] = nd, u
                changed = True

    if dist[target] == float("inf"):
        return dist[target], [], len(regions)
    path, cur = [], target
    seen = set()
    while cur != source:
        if cur in seen or cur not in parent:
            return float("inf"), [], len(regions)
        seen.add(cur)
        path.append(cur)
        cur = parent[cur]
    path.append(source)
    return dist[target], path[::-1], len(regions)
