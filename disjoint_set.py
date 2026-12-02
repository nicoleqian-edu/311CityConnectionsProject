# Disjoint set with union by rank and path compression.

class DisjointSet:
    def __init__(self, n):
        # every vertex starts as its own root with rank 0
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        # walk up to the root
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        # path compression: point everything on the path at the root
        while self.parent[x] != root:
            nxt = self.parent[x]
            self.parent[x] = root
            x = nxt
        return root

    def union(self, a, b):
        # returns True if a and b were in different sets and got merged
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            return False
        # smaller rank goes under larger rank
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True
