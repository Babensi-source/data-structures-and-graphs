from datastructures.stack import Stack


class DFSPaths:
    def __init__(self, graph, start_index):
        self._graph = graph
        self._start_index = start_index
        self._visited = [False] * graph.get_size()
        self._edgeTo = [0] * graph.get_size()
        self._found_cycle = False
        self._dfs(start_index)

    # Iterative depth-first search using an explicit stack
    def _dfs(self, v):
        n = self._graph.get_size()
        state = [0] * n  # 0=unvisited, 1=in current path, 2=done

        stack = Stack()
        stack.push((v, 0))  # (node, next_neighbour_index)

        self._edgeTo[v] = v

        while not stack.is_empty():
            current, i = stack.peek()

            if state[current] == 0:
                state[current] = 1
                self._visited[current] = True

            neighbours = self._graph.get_neighbours(current)

            if i >= len(neighbours):
                state[current] = 2
                stack.pop()
                continue

            nxt = neighbours[i]

            # move index forward for current frame
            stack.pop()
            stack.push((current, i + 1))

            if state[nxt] == 0:
                self._edgeTo[nxt] = current
                stack.push((nxt, 0))
            elif state[nxt] == 1:
                self._found_cycle = True

    # return True if there is a path from start_index -> v
    def has_path_to(self, v):
        return self._visited[v]

    # Return the path as a List ex [0, 1, 2, 5, 4]
    def path_to(self, v):
        if not self.has_path_to(v):
            return []
        path = []
        x = v
        while x != self._start_index:
            path.append(x)
            x = self._edgeTo[x]
        path.append(self._start_index)
        path.reverse()
        return path

    # return True if there is a cycle in the graph
    def has_cycle(self):
        return self._found_cycle
