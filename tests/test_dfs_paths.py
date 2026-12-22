import pytest
from graphs.graph import Graph
from graphs.dfs_paths import DFSPaths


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
    return DFSPaths(Graph(nodes, edges), 0)


def test_path_to(thePath):
    assert thePath.path_to(4) == [0, 1, 2, 5, 4] or thePath.path_to(4) == [0, 1, 4]


def test_has_path_to(thePath):
    assert thePath.has_path_to(8)


def test_has_cycle(thePath):
    nodes = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    edges = [
        [0, 1], [0, 3],
        [1, 2], [1, 4],
        [2, 5],
        [3, 6],
        [4, 5],
        [6, 7],
        [7, 8]
    ]
    nonCyclePath = DFSPaths(Graph(nodes, edges), 0)

    assert thePath.has_cycle()
    assert not nonCyclePath.has_cycle()
