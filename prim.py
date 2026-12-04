from min_heap import Min_Heap
import csv
import time
import cProfile

def read_file(filename, col1, col2):
    df = []
    num_vertices = 0
    with open(filename, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            edge_id = int(row["Edge ID"])
            u = int(row[col1])
            v = int(row[col2])
            w = float(row["L2 Distance"])
            df.append((edge_id, u, v, w))
            num_vertices = max(num_vertices, u + 1, v + 1)
    return df, num_vertices

def adj_list(df, num_vertices):
  adj = [[] for _ in range(num_vertices)]
  edges = []
  for row in df:
    e = row[0]
    u = row[1]
    v = row[2]
    w = row[3]
    adj[u].append((v, w, e))
    adj[v].append((u, w, e))
    edges.append((u,v))
  return adj, edges

def get_sol_map(edges, sol):
    sol_map = []
    for e in sol:
        sol_map.append(edges[e])
    return sol_map

def prim(vertices, adjacency):
    """Return the edges in one Prim MST.

    vertices is a set of vertex IDs and adjacency maps each vertex to
    (neighbour, edge) pairs, where edge is (id, u, v, length).
    """
    # Keep compatibility with the old adjacency-list form used by this file's
    # standalone main function.
    if isinstance(vertices, list) and isinstance(adjacency, int):
        adj = vertices
        num_vertices = adjacency
        pq = Min_Heap()
        visited = [False] * num_vertices
        weight = 0
        sol = []

        if num_vertices:
            pq.enqueue((0, 0, -1))

        while pq:
            u, w, e = pq.dequeue()

            if visited[u]:
                continue

            visited[u] = True
            weight += w

            if e != -1:
                sol.append(e)

            for neighbour in adj[u]:
                v = neighbour[0]
                if not visited[v]:
                    pq.enqueue((v, neighbour[1], neighbour[2]))

        return weight, sol

    if not vertices:
        return []

    pq = Min_Heap()
    visited = set()
    chosen = []

    start = next(iter(vertices))
    pq.enqueue((start, 0, None))

    while pq:
        u, w, edge = pq.dequeue()

        if u in visited:
            continue

        visited.add(u)
        if edge is not None:
            chosen.append(edge)

        for v, candidate in adjacency[u]:
            if v not in visited:
                pq.enqueue((v, candidate[3], candidate))

    return chosen

def main():
    places = ["CA", "SF", "NA", "TG", "OL"]
    mstart = time.perf_counter()
    for place in places:
        start = time.perf_counter()
        df, num_vertices = read_file('Maps/'+place + ' Network’s Edges (Edge ID, Start Node ID, End Node ID, L2 Distance).csv', 'Start Node ID', 'End Node ID')
        adj, edges = adj_list(df, num_vertices)
        weight, sol_edges = prim(adj, num_vertices)
        print(place+":", weight)
        end = time.perf_counter()
        elapsed = end - start
        print(f'{place} Time taken: {elapsed:.6f} seconds')
    mend = time.perf_counter()
    melapsed = mend - mstart
    print(f'Total time taken: {melapsed:.6f} seconds')

# cProfile.run('main()')
if __name__ == "__main__":
    main()