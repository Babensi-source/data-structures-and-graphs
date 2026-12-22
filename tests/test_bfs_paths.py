import pytest
from graphs.graph import Graph
from graphs.bfs_paths import BFSPaths


@pytest.fixture
def thePath():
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
    return BFSPaths(Graph(nodes, edges), 0)


def test_path_to(thePath):
    assert thePath.path_to(4) == [0, 1, 4]


def test_has_path_to(thePath):
    assert thePath.has_path_to(8)
