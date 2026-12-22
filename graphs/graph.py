from graphs.edge import Edge


class Graph:
    def __init__(self, vertices=[], edges=[]):
        self._vertices = vertices
        self._neighbours = self._build_adjacency_list(edges)
        self._size = len(vertices)

    # Internal function to create adjacency list with Edges
    def _build_adjacency_list(self, edges):
        neighbours = [[] for _ in range(len(self._vertices))]
        for i in range(len(edges)):
            u = edges[i][0]
            v = edges[i][1]
            neighbours[u].append(Edge(u, v))
        return neighbours

    # returns list of vertices
    def get_vertices(self):
        return self._vertices

    # Add new vertex
    def add_vertex(self, v):
        self._vertices.append(v)
        self._neighbours.append([])
        self._size += 1

    # Add new Edge
    def add_edge(self, u: int, v: int):
        if 0 <= u < self._size and 0 <= v < self._size:
            if not self.has_edge(u, v):
                self._neighbours[u].append(Edge(u, v))
                self._neighbours[v].append(Edge(v, u))

    # return size
    def get_size(self):
        return self._size

    # Index for a specific vertex
    def index(self, vertex):
        return self._vertices.index(vertex)

    # Get degree for specific vertex
    def get_degree(self, v):
        return len(self._neighbours[v])

    # Get mean-degree for graph
    def get_average_degree(self):
        if self._size == 0:
            return 0
        total = 0
        for v in range(self._size):
            total += self.get_degree(v)
        return total / self._size

    # get neighbours for specific Vertex
    def get_neighbours(self, v):
        neighbours = []
        for e in self._neighbours[v]:
            neighbours.append(e.v)
        return neighbours

    # Returns True if vertex are adjacent
    def has_edge(self, u, v):
        for e in self._neighbours[u]:
            if e.v == v:
                return True
        return False

    # returns dot format
    def get_dot(self):
        s = "graph g {\n"
        s += "rankdir=LR;\n"
        s += "node [shape=circle];\n"
        added = set()
        for u in range(self._size):
            for e in self._neighbours[u]:
                edge = tuple(sorted((e.u, e.v)))
                if edge not in added:
                    s += f"{e.u} -- {e.v}\n"
                    added.add(edge)
        s += "}\n"
        return s
