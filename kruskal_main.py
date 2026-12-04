"""
CSCI 311 City Connections Project
Nicole Qian, Sanda Tan, Carlos Stolper

Description:
This file takes in a file storing a graph representation. From this file, we will use two different
algorithms to find multiple minimum spanning trees (MSTs) of the graph, while also trying to make the 
code as fast as possible.

"""

import argparse
import sys
import time
from collections import defaultdict

import kruskal

# constants to represent the data for an edge in a tuple
EDGE_ID = 0
START_ID = 1
END_ID = 2
LENGTH = 3

# reading in a graph from the file
def read_graph(path):
    edges = []
    adjacency = defaultdict(list)
    vertices = set()

    with open(path, "r") as f:
        for line_num, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            parts = line.split()
            if len(parts) != 4:
                print(f"error: missing edge data in line {line_num}")
                continue

            try:
                edge_id = int(parts[0])
                start = int(parts[1])
                end =  int(parts[2])
                length = float(parts[3])
            except ValueError:
                print(f"error: could not parse line {line_num}", file=sys.stderr)
                continue

            edge = (edge_id, start, end, length)
            edges.append(edge)
            adjacency[start].append((end, edge))
            adjacency[end].append((start, edge))
            vertices.add(start)
            vertices.add(end)

    return edges, adjacency, vertices


# creating an output file that has the same format as the input file
def write_edges(path, edges, header=None):
    with open(path, "w") as f:
        if header:
            for h in header.splitlines():
                f.write(f"# {h}\n")
        for edge_id, start, end, length in edges:
            f.write(f"{edge_id} {start} {end} {length}\n")


def main():
    parser = argparse.ArgumentParser(description="Compute an MST of an edge-list graph.")
    parser.add_argument("input")
    parser.add_argument("output")

    args = parser.parse_args()
    edges, adjacency, vertices = read_graph(args.input)

    start_time = time.perf_counter()
    mst_edges = kruskal(vertices, edges)
    elapsed = time.perf_counter() - start_time

    total = sum(e[3] for e in mst_edges)
    print(f"kruskal: {len(mst_edges)} edges, total length: {total:.6f}, time elapsed: {elapsed:.3f}s")

    print(f"Output to: {args.output}")

if __name__ == "__main__":
    main()