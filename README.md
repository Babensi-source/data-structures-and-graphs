# Data Structures and Graph Algorithms

Classic data structures and graph algorithms implemented from scratch in Python, without using the standard library's ready-made versions.

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white) ![pytest](https://img.shields.io/badge/tested%20with-pytest-0A9EDC?logo=pytest&logoColor=white)

## What's inside

| Structure | How it works |
| --- | --- |
| [Hash map](datastructures/hash_map.py) | Open addressing with quadratic probing, prime table sizes and automatic rehashing |
| [Binary search tree set](datastructures/bst_set.py) | Recursive insert, search and delete, two traversals, Graphviz export |
| [Min-heap](datastructures/heap.py) | Array-based, with percolate up and down |
| [Deque](datastructures/deque.py) and [stack](datastructures/stack.py) | Linked nodes and a list-backed stack |

| Algorithm | How it works |
| --- | --- |
| [Breadth-first search](graphs/bfs_paths.py) | Queue-based, finds a path with the fewest edges |
| [Depth-first search](graphs/dfs_paths.py) | Iterative with an explicit stack, also detects cycles in directed graphs |
| [Prim's algorithm](graphs/weighted_graph.py) | Builds a minimum spanning tree using the min-heap |

## Example

```python
from graphs.weighted_graph import WeightedGraph

graph = WeightedGraph(["A", "B", "C", "D"], [])
graph.add_edge(0, 1, 4)
graph.add_edge(0, 2, 1)
graph.add_edge(2, 1, 2)
graph.add_edge(1, 3, 5)

mst = graph.get_mst()
print(mst.getTotalWeight())  # 8
print(mst.getPath(3))        # ['D', 'B', 'C', 'A']
```

## Run the tests

```bash
pip install pytest
pytest
```

The tests cover the graph classes, both searches and the minimum spanning tree.

## Background

Built for the course Programming and Data Structures at Linnaeus University. The course supplied class skeletons, helper classes and some of the tests.
