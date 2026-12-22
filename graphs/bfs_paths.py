from datastructures.deque import Deque


class BFSPaths:
    def __init__(self, graph, start_index):
        self._graph = graph
        self._start_index = start_index
        self._visited = [False] * graph.get_size()
        self._edgeTo = [0] * graph.get_size()
        self._bfs(start_index)

    # Iterative breadth-first search using a queue
    def _bfs(self, start_index):
        q = Deque()
        self._visited[start_index] = True
        self._edgeTo[start_index] = start_index
        q.add_last(start_index)

        while not q.is_empty():
            v = q.remove_first()
            for w in self._graph.get_neighbours(v):
                if not self._visited[w]:
                    self._visited[w] = True
                    self._edgeTo[w] = v
                    q.add_last(w)

    # return True if there is a path from start_index -> v
    def has_path_to(self, v):
        return self._visited[v]

    # Return the path as a List ex [0, 1, 2, 5, 4]
    def path_to(self, v):
        if not self.has_path_to(v):
            return None
        path = []
        x = v
        while x != self._start_index:
            path.append(x)
            x = self._edgeTo[x]
        path.append(self._start_index)
        path.reverse()
        return path
