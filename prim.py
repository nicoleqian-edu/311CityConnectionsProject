from min_heap import Min_Heap
import pandas as pd

def read_file(filename, col1, col2):
    df = pd.read_excel(filename)
    num_vertices = max(df[col1].max(), df[col2].max())
    return df, num_vertices

def adj_list(df, num_vertices):
  adj = [[] for _ in range(num_vertices)]
  edges = []
  for row in df.itertuples(index=False):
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

def prim(adj, num_vertices):

    pq = Min_Heap()
    visited = [False] * num_vertices
    num_visited = 0
    weight = 0
    sol = []

    # (node, weight, edge) -- change node back to 0
    pq.enqueue((0, 0, -1))

    while pq and num_visited < num_vertices:
        u, w, e = pq.dequeue()

        if visited[u]:
            continue

        visited[u] = True
        weight += w

        if e != -1:
            sol.append(e)

        for neighbour in adj[u]:
            v = neighbour[0]
            if visited[v] == False:
                pq.enqueue((v, neighbour[1], neighbour[2]))

    return weight, sol

def main():
    df, num_vertices = read_file('data/prim.xlsx', 'Start Node ID', 'End Node ID')
    adj, edges = adj_list(df, num_vertices)
    weight, sol_edges = prim(adj, num_vertices)
    print(weight, sol_edges)