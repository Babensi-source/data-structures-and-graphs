# A BST based implementation of a set
# ==> no duplicate elements


class BstNode:
    def __init__(self, value, left, right):
        self.value = value
        self.left = left
        self.right = right

    def add(self, val):
        if val < self.value:
            if self.left is None:
                self.left = BstNode(val, None, None)
            else:
                self.left.add(val)
        elif val > self.value:
            if self.right is None:
                self.right = BstNode(val, None, None)
            else:
                self.right.add(val)

    def __str__(self):
        txt = ""
        if self.left is not None:
            txt += self.left.__str__()
        txt += str(self.value) + " "
        if self.right is not None:
            txt += self.right.__str__()
        return txt

    def search(self, val):
        if val == self.value:
            return True
        if val < self.value:
            if self.left is None:
                return False
            return self.left.search(val)
        else:
            if self.right is None:
                return False
            return self.right.search(val)

    def count(self):
        c = 1
        if self.left is not None:
            c += self.left.count()
        if self.right is not None:
            c += self.right.count()
        return c

    def count_internal(self):
        if self.left is None and self.right is None:
            return 0
        c = 1
        if self.left is not None:
            c += self.left.count_internal()
        if self.right is not None:
            c += self.right.count_internal()
        return c

    def max_depth(self):
        left_depth = 0
        right_depth = 0
        if self.left is not None:
            left_depth = self.left.max_depth()
        if self.right is not None:
            right_depth = self.right.max_depth()
        return 1 + max(left_depth, right_depth)

    def lr_inorder(self, lst):
        if self.left is not None:
            self.left.lr_inorder(lst)
        lst.append(self.value)
        if self.right is not None:
            self.right.lr_inorder(lst)

    def rl_postorder(self, lst):
        if self.right is not None:
            self.right.rl_postorder(lst)
        if self.left is not None:
            self.left.rl_postorder(lst)
        lst.append(self.value)

    def dot(self, parent):
        txt = ""
        if parent is not None:
            txt += f" {parent.value} -- {self.value}\n"
        if self.left is not None:
            txt += self.left.dot(self)
        if self.right is not None:
            txt += self.right.dot(self)
        return txt

    # Find node X to be deleted
    # - Case 1: X with no left child ==> replace X with right child of X
    # - Case 2: X as a left child ==> find max in left subtree,
    # move max value to X and remove max node
    def delete(self, value, parent):
        if value < self.value:
            if self.left is None:
                return False
            return self.left.delete(value, self)
        elif value > self.value:
            if self.right is None:
                return False
            return self.right.delete(value, self)

        # self is now the node to remove
        if self.left is None:
            if parent is None:
                return False  # the root is handled in BstSet.delete
            if parent.left == self:
                parent.left = self.right
            else:
                parent.right = self.right
            return True

        # find the max value in the left subtree
        max_parent = self
        max_node = self.left
        while max_node.right is not None:
            max_parent = max_node
            max_node = max_node.right

        self.value = max_node.value

        if max_parent == self:
            max_parent.left = max_node.left
        else:
            max_parent.right = max_node.left

        return True


class BstSet:

    def __init__(self):
        self.root = None

    # Adds value val to tree (if it doesn't already exist)
    def add(self, val):
        if self.root is None:
            self.root = BstNode(val, None, None)
        else:
            self.root.add(val)

    # Returns a string representation of the tree values.
    # Sorted with smallest value first
    def __str__(self):
        txt = "{ "
        if self.root is not None:
            txt += self.root.__str__()
        return txt + "}"

    # Returns True if value val is stored in tree,
    # Otherwise False
    def search(self, val):
        if self.root is None:
            return False
        else:
            return self.root.search(val)

    # Count total number of nodes in the tree
    def size(self):
        if self.root is None:
            return 0
        else:
            return self.root.count()

    # Count number of internal nodes
    # ==> not including leafs
    def count_internal(self):
        if self.root is None:
            return 0
        else:
            return self.root.count_internal()

    # Number of nodes in longest root-to-leaf path
    def max_depth(self):
        if self.root is None:
            return 0
        else:
            return self.root.max_depth()

    # Returns a list of values in left-to-right post-order
    def lr_inorder(self):
        lst = []
        if self.root is not None:
            self.root.lr_inorder(lst)
        return lst

    # Returns a list of values in right-to-left post-order
    def rl_postorder(self):
        lst = []
        if self.root is not None:
            self.root.rl_postorder(lst)
        return lst

    # Delete a node with value val from tree. Returns True if successful
    # and False if value val doesn't exist in tree.
    # Extra care taken for removing the root.
    def delete(self, val):
        if self.root is None:
            return False

        if self.root.value == val and self.root.left is None:
            self.root = self.root.right  # handles both None and right child
            return True

        return self.root.delete(val, None)

    # Returns a string representing a DOT markup of
    # the BST suitable for Graphviz Online.
    def dot(self):
        if self.root is None:
            return "No nodes ==> no graph markup"
        else:
            dot_text = "graph BST {\n"
            dot_text += self.root.dot(None)  # None as parent
            dot_text += "}"
            return dot_text
