import pytest
from graphs.weighted_graph import WeightedGraph


@pytest.fixture
def theGraph():
    nodes = [0, 1, 2, 3, 4]
    edges = [
        [0, 1, 4], [0, 3, 7], [0, 4, 1],
        [1, 0, 4], [1, 2, 3], [1, 4, 3],
        [2, 1, 3], [2, 4, 3], [2, 3, 5],
        [3, 2, 5], [3, 0, 7], [3, 4, 2],
        [4, 0, 1], [4, 2, 3], [4, 1, 3], [4, 3, 2]]

    return WeightedGraph(nodes, edges)


def test_size(theGraph):
    expected = 5
    assert theGraph.get_size() == expected


def test_add_vertex(theGraph):
    theGraph.add_vertex(97)
    vertices = theGraph.get_vertices()
    expectedSize = 6
    assert theGraph.get_size() == expectedSize
    assert vertices[5] == 97


def test_get_vertices(theGraph):
    vertices = theGraph.get_vertices()
    for i in range(theGraph.get_size()):
        assert vertices[i] == i


def test_has_edge(theGraph):
    assert theGraph.has_edge(2, 3)


def test_add_edge(theGraph):
    theGraph.add_edge(0, 2)
    assert theGraph.has_edge(0, 2)


def test_index(theGraph):
    expectedIndex = 4
    assert theGraph.index(4) == expectedIndex


def test_get_degree(theGraph):
    expected = 3
    assert theGraph.get_degree(1) == expected


def test_average_degree(theGraph):
    expectedAverage = 3.2
    assert theGraph.get_average_degree() == expectedAverage


def test_get_neighbours(theGraph):
    expected = [0, 2, 4]
    assert theGraph.get_neighbours(1) == expected
