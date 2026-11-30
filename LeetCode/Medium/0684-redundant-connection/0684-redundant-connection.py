class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        ###Union Find

        uF = UnionFind(len(edges))

        for edge in edges:
            if not uF.union(edge[0], edge[1]):
                return edge

class UnionFind:
    def __init__(self, n):
        self.rank = {}
        self.parents = {}

        for i in range(1, n + 1):
            self.rank[i] = 1
            self.parents[i] = i
    
    def find(self, node):
        parent = self.parents[node]

        while parent != self.parents[parent]:
            parent = self.parents[parent]
            self.parents[node] = parent
        return parent
    
    def union(self, node1, node2):
        p1 = self.find(node1)
        p2 = self.find(node2)

        if p1 == p2:
            return False

        if self.rank[p1] > self.rank[p2]:
            self.parents[p2] = p1
        elif self.rank[p1] < self.rank[p2]:
            self.parents[p1] = p2
        else:
            self.parents[p2] = p1
            self.rank[p1] += 1
        return True


