class Edge:
    def __init__(self, u, v):
        self._u, self._v = u, v

    @property
    def u(self):
        return self._u

    @u.setter
    def u(self, node):
        self._u = node

    @property
    def v(self):
        return self._v

    @v.setter
    def v(self, node):
        self._v = node

    def __str__(self):
        return f"({self._u}, {self._v})"

    def __repr__(self):
        return f"({self._u}, {self._v})"
