import pytest
from graphs.graph import Graph


@pytest.fixture
def theGraph():
    nodes = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    edges = [[0, 1], [0, 3],
             [1, 0], [1, 2], [1, 4],
             [2, 1], [2, 5],
             [3, 0], [3, 6],
             [4, 1], [4, 5],
             [5, 2], [5, 4],
             [6, 3], [6, 7],
             [7, 6], [7, 8],
             [8, 7]]
    return Graph(nodes, edges)


def test_size(theGraph):
    expected = 9
    assert theGraph.get_size() == expected


def test_add_vertex(theGraph):
    theGraph.add_vertex(97)
    vertices = theGraph.get_vertices()
    expectedSize = 10
    assert theGraph.get_size() == expectedSize
    assert vertices[9] == 97


def test_get_vertices(theGraph):
    vertices = theGraph.get_vertices()
    for i in range(theGraph.get_size()):
        assert vertices[i] == i


def test_has_edge(theGraph):
    assert theGraph.has_edge(6, 7)


def test_add_edge(theGraph):
    theGraph.add_edge(0, 8)
    assert theGraph.has_edge(0, 8)


def test_index(theGraph):
    expectedIndex = 4
    assert theGraph.index(4) == expectedIndex


def test_get_degree(theGraph):
    expected = 3
    assert theGraph.get_degree(1) == expected


def test_average_degree(theGraph):
    expectedAverage = 2
    assert theGraph.get_average_degree() == expectedAverage


def test_get_neighbours(theGraph):
    expected = [0, 2, 4]
    assert theGraph.get_neighbours(1) == expected
