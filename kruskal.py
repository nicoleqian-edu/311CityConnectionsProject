# Kruskal's algorithm. An edge is a tuple (id, u, v, length).

from disjoint_set import DisjointSet


def kruskal(edges):
    if not edges:
        return []

    # vertex ids are ints, so size the sets by the largest id
    n = max(max(e[1], e[2]) for e in edges) + 1
    sets = DisjointSet(n)

    chosen = []
    # shortest edges first
    for e in sorted(edges, key=lambda e: e[3]):
        # keep the edge only if it joins two separate groups
        if sets.union(e[1], e[2]):
            chosen.append(e)
    return chosen


if __name__ == "__main__":
    # small test: square A-B-D-C with weights 1, 2, 3, 4
    test = [(0, 0, 1, 1.0), (1, 0, 2, 4.0), (2, 1, 3, 2.0), (3, 2, 3, 3.0)]
    result = kruskal(test)
    print(result)
    print("total:", sum(e[3] for e in result))
