class Edge:
    def __init__(self, u, v, w):
        self._u, self._v, self._w = u, v, w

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

    @property
    def w(self):
        return self._w

    @w.setter
    def w(self, weight):
        self._w = weight

    def __str__(self):
        return f"({self._u}, {self._v}, {self._w})"

    def __repr__(self):
        return f"({self._u}, {self._v}, {self._w})"
