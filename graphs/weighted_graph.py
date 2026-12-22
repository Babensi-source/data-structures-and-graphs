from graphs.graph import Graph
from graphs.weighted_edge import Edge
from datastructures.heap import Heap
from graphs.tree import MST


class WeightedGraph(Graph):
    def __init__(self, vertices=[], edges=[]):
        super().__init__(vertices, edges)

    def _build_adjacency_list(self, edges):
        neighbours = [[] for _ in range(len(self._vertices))]
        for u, v, w in edges:
            neighbours[u].append(Edge(u, v, w))
        return neighbours

    def add_edge(self, u: int, v: int, w: float = 0):
        if 0 <= u < self._size and 0 <= v < self._size:
            if not self.has_edge(u, v):
                self._neighbours[u].append(Edge(u, v, w))
                self._neighbours[v].append(Edge(v, u, w))

    def get_dot(self):
        s = "graph G {\n"
        # nodes
        for v in self._vertices:
            s += f" {v};\n"
        # edges with weights (undirected, avoid duplicates)
        added = set()
        for u in range(len(self._neighbours)):
            for e in self._neighbours[u]:
                edge = tuple(sorted((e.u, e.v)))
                if edge not in added:
                    s += f" {e.u} -- {e.v} [label=\"{e.w}\"];\n"
                    added.add(edge)
        s += "}\n"
        return s

    def getEdges(self, u):
        return self._neighbours[u]

    # Prim's algorithm: always take the cheapest edge out of the tree
    def get_mst(self, start=0):
        n = len(self._vertices)
        parent = [-1] * n
        in_tree = [False] * n
        T = []
        total_weight = 0

        heap = Heap()
        heap.add((0, -1, start))  # (weight, from, to)

        while not heap.is_empty() and len(T) < n:
            w, frm, u = heap.pull_high()  # pulls smallest now

            if in_tree[u]:
                continue

            in_tree[u] = True
            T.append(u)

            if frm != -1:
                parent[u] = frm
                total_weight += w

            for e in self.getEdges(u):
                v = e.v
                if not in_tree[v]:
                    heap.add((e.w, u, v))

        return MST(start, parent, T, total_weight, self._vertices)
