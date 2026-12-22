import pytest
from graphs.weighted_graph import WeightedGraph


# same graph as in test_weighted_graph.py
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


# the total weight is correct
def test_mst_weight(theGraph):
    mst = theGraph.get_mst(0)
    assert mst.getTotalWeight() == 9


# every vertex is included
def test_mst_vertices(theGraph):
    mst = theGraph.get_mst(0)
    assert mst.getNumberOfVerticesFound() == 5


# the tree starts from the chosen vertex
def test_mst_root(theGraph):
    mst = theGraph.get_mst(0)
    assert mst.getRoot() == 0


# vertex 3 can reach the root
def test_mst_path(theGraph):
    mst = theGraph.get_mst(0)
    path = mst.getPath(3)
    assert 3 in path
    assert 0 in path
