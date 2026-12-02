import heapq

# Same two graphs as in dijkstra.py. Each edge is (vertex1, vertex2, cost).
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


def prim(graph, start):
    """Build the minimum spanning tree. Prints each step."""
    in_tree = {start}          # towns already connected
    heap = []                  # roads leading out of the tree, cheapest first
    tree_edges = []
    total = 0
    step = 1

    for v, cost in graph[start].items():
        heapq.heappush(heap, (cost, start, v))

    while heap and len(in_tree) < len(graph):
        cost, u, v = heapq.heappop(heap)     # cheapest road out of the tree
        if v in in_tree:                     # that town is already connected
            continue
        in_tree.add(v)
        tree_edges.append((u, v, cost))
        total += cost
        print(f"Step {step}: add road {u}-{v} (cost {cost}), total so far {total}")
        step += 1

        for w, c in graph[v].items():        # new roads now leave the tree
            if w not in in_tree:
                heapq.heappush(heap, (c, v, w))

    return tree_edges, total


def run(name, edges):
    print("=" * 55)
    print(name + " - Prim's minimum spanning tree from A")
    print("=" * 55)
    graph = build_graph(edges)
    tree_edges, total = prim(graph, "A")

    print()
    print("Roads in the minimum spanning tree:")
    for u, v, cost in tree_edges:
        print(f"  {u} - {v} (cost {cost})")
    print("Number of roads:", len(tree_edges))
    print("Total cost:", total)
    print()


# ---------- RUN THE PROGRAM ----------
run("FIGURE 1", figure1)
run("FIGURE 2", figure2)