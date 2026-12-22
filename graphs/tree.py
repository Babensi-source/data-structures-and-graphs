class Tree:
    def __init__(self, root, parent, searchOrders, vertices):
        self.root = root  # selected root
        self.parent = parent
        self.searchOrders = searchOrders
        self.vertices = vertices

    # Return the root of the tree
    def getRoot(self):
        return self.root

    # Return the parent of vertex v
    def getParent(self, index):
        return self.parent[index]

    # Return an array representing search order
    def getSearchOrders(self):
        return self.searchOrders

    # Return number of vertices found
    def getNumberOfVerticesFound(self):
        return len(self.searchOrders)

    # Return the path of vertices from a vertex index to the root
    def getPath(self, index):
        path = []
        current = index
        while current != -1:
            path.append(self.vertices[current])
            current = self.parent[current]
        return path

    # Print a path from the root to vertex v
    def printPath(self, index):
        path = self.getPath(index)
        print(f"Path from {self.vertices[self.root]} to "
              f"{self.vertices[index]} : ", end="")
        for i in range(len(path)-1, -1, -1):  # print backwards
            print(path[i], end=" ")
        print()  # new line

    # Print the whole tree
    def printTree(self):
        print(f"Root is: {self.vertices[self.root]}")
        print("Edges: ", end="")
        for i in range(len(self.parent)):
            if self.parent[i] != -1:
                print(f"({self.vertices[self.parent[i]]}, "
                      f"{self.vertices[i]})", end="")
        print()


class MST(Tree):
    def __init__(self, startIndex, parent, T, totalWeight, vertices):
        super().__init__(startIndex, parent, T, vertices)
        self.totalWeight = totalWeight

    def getTotalWeight(self):
        return self.totalWeight


class SPT(Tree):
    def __init__(self, sourceIndex, parent, T, costs, vertices):
        super().__init__(sourceIndex, parent, T, vertices)
        self.costs = costs

    def getCost(self, v):
        return self.costs[v]

    def printPaths(self):
        print(f"All shortest paths from {self.vertices[self.root]} :")
        for i in range(len(self.costs)):
            self.printPath(i)
            print(f"(cost: {self.costs[i]})")
