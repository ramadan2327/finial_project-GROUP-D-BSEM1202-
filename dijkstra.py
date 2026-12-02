import heapq

# Each edge is (vertex1, vertex2, cost). Roads work both ways.
figure1 = [
    ("A", "D", 4), ("B", "D", 8), ("B", "C", 2), ("C", "E", 5),
    ("C", "J", 10), ("D", "F", 6), ("D", "G", 3), ("D", "K", 6),
    ("D", "H", 9), ("E", "H", 4), ("E", "I", 9), ("E", "J", 2),
    ("F", "G", 1), ("F", "K", 7), ("G", "K", 4), ("H", "K", 6),
    ("H", "I", 3), ("I", "J", 7), ("J", "L", 1),
]

figure2 = [
    ("A", "B", 2), ("B", "C", 3), ("A", "D", 15), ("B", "D", 5),
    ("B", "E", 17), ("C", "E", 12), ("C", "F", 18), ("D", "E", 4),
    ("E", "F", 13), ("D", "G", 6), ("E", "G", 11), ("E", "H", 7),
    ("G", "H", 19), ("F", "H", 14), ("A", "I", 9), ("I", "G", 8),
    ("G", "J", 1), ("H", "J", 16), ("I", "J", 1),
]


def build_graph(edges):
    """Turn the edge list into a dictionary: graph[u][v] = cost."""
    graph = {}
    for u, v, cost in edges:
        graph.setdefault(u, {})[v] = cost
        graph.setdefault(v, {})[u] = cost
    return graph


def print_matrix(graph):
    """Print the adjacency matrix (0 means no direct road)."""
    vertices = sorted(graph)
    print("    " + "".join(f"{v:>4}" for v in vertices))
    for u in vertices:
        row = "".join(f"{graph[u].get(v, 0):>4}" for v in vertices)
        print(f"{u:>4}" + row)


def dijkstra(graph, start):
    """Find the cheapest cost from start to every vertex. Prints each step."""
    dist = {v: float("inf") for v in graph}   # best cost so far
    previous = {v: None for v in graph}       # who we came from
    dist[start] = 0
    visited = set()
    heap = [(0, start)]                       # always gives the smallest cost first
    step = 1

    while heap:
        d, u = heapq.heappop(heap)
        if u in visited:
            continue
        visited.add(u)                        # lock this vertex in
        print(f"Step {step}: lock in {u} (cost {d})")
        step += 1

        for v, cost in graph[u].items():
            if v not in visited and d + cost < dist[v]:
                dist[v] = d + cost
                previous[v] = u
                heapq.heappush(heap, (dist[v], v))
                print(f"    update {v}: {d} + {cost} = {d + cost}")

    return dist, previous


def get_path(previous, target):
    """Follow 'previous' backwards from target to the start."""
    path = []
    while target is not None:
        path.append(target)
        target = previous[target]
    path.reverse()
    return path


def run(name, edges, target=None):
    print("=" * 55)
    print(name)
    print("=" * 55)
    graph = build_graph(edges)

    print("Adjacency matrix (0 = no direct road):")
    print_matrix(graph)
    print()

    dist, previous = dijkstra(graph, "A")

    print()
    print("Shortest paths from A:")
    for v in sorted(graph):
        if v != "A":
            path = " -> ".join(get_path(previous, v))
            print(f"  A to {v}: cost {dist[v]}, path {path}")

    if target:
        print()
        print(f"Lowest cost path from A to {target}: "
              f"{' -> '.join(get_path(previous, target))}")
        print(f"Total cost: {dist[target]}")
    print()


# ---------- RUN THE PROGRAM ----------
run("FIGURE 1", figure1, target="L")
run("FIGURE 2", figure2)