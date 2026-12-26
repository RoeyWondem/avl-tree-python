"""Implementation of a self-balancing AVL Tree and standard Binary Search Tree (BST)."""


class AVLNode:
    """Represents a node in an AVL / Binary Search Tree."""

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.parent = None
        self.height = 0

    def is_real_node(self):
        """Return True if this node is a real node, or False if it is a virtual sentinel."""
        return self.key is not None and self.height != -1


class AVLTree:
    """Dual-mode Binary Search Tree supporting self-balancing AVL mode and standard BST mode.

    Args:
        is_avl (bool): If True, maintains AVL balance via rotations; otherwise operates as a standard BST.
    """

    def __init__(self, is_avl=True):
        self.is_avl = is_avl
        self.tree_size = 0
        self.virtual_node = AVLNode(None, None)
        self.virtual_node.height = -1
        self.root = self.virtual_node

    def search(self, key):
        """Search for a node by key starting from the root.

        Returns:
            tuple[AVLNode | None, int]: (node or None, search_steps)
        """
        if not self.root.is_real_node():
            return None, 1

        curr = self.root
        search_time = 1

        while curr.is_real_node():
            if curr.key == key:
                return curr, search_time
            elif curr.key > key:
                curr = curr.left
            else:
                curr = curr.right

            if curr.is_real_node():
                search_time += 1

        return None, search_time + 1

    def insert(self, key, val):
        """Insert a unique key-value pair into the tree.

        Returns:
            tuple[AVLNode, int, int, int]: (inserted_node, search_steps, rotations, height_changes)
        """
        search_time = 1
        rotations = 0
        height_changes = 0
        curr = self.root
        parent = None

        while curr.is_real_node():
            parent = curr
            if key < curr.key:
                curr = curr.left
            else:
                curr = curr.right
            search_time += 1

        new_node = AVLNode(key, val)
        new_node.parent = parent
        new_node.left = self.virtual_node
        new_node.right = self.virtual_node
        new_node.height = 0

        if parent is None:
            self.root = new_node
        elif key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node

        self.tree_size += 1

        # Return immediately for regular BST without maintaining node heights
        if not self.is_avl:
            return new_node, search_time, rotations, height_changes

        # AVL Rebalancing
        curr = parent
        while curr is not None and curr.is_real_node():
            old_height = curr.height
            curr.height = 1 + max(curr.left.height, curr.right.height)
            bf = curr.left.height - curr.right.height

            if abs(bf) < 2 and curr.height == old_height:
                break
            elif abs(bf) < 2 and curr.height != old_height:
                height_changes += 1
                curr = curr.parent
            elif abs(bf) == 2:
                if bf == 2:
                    left_bf = curr.left.left.height - curr.left.right.height
                    if left_bf >= 0:
                        self.right_rotation(curr)
                        rotations += 1
                    else:
                        self.left_rotation(curr.left)
                        self.right_rotation(curr)
                        rotations += 2
                else:
                    right_bf = curr.right.left.height - curr.right.right.height
                    if right_bf <= 0:
                        self.left_rotation(curr)
                        rotations += 1
                    else:
                        self.right_rotation(curr.right)
                        self.left_rotation(curr)
                        rotations += 2
                break

        return new_node, search_time, rotations, height_changes

    def right_rotation(self, B):
        """Perform a right rotation rooted at node B."""
        A = B.left
        B.left = A.right

        if A.right.is_real_node():
            A.right.parent = B

        A.parent = B.parent
        if B.parent is None:
            self.root = A
        elif B == B.parent.right:
            B.parent.right = A
        else:
            B.parent.left = A

        A.right = B
        B.parent = A

        B.height = 1 + max(B.left.height, B.right.height)
        A.height = 1 + max(A.left.height, A.right.height)

    def left_rotation(self, A):
        """Perform a left rotation rooted at node A."""
        B = A.right
        A.right = B.left

        if B.left.is_real_node():
            B.left.parent = A

        B.parent = A.parent
        if A.parent is None:
            self.root = B
        elif A == A.parent.left:
            A.parent.left = B
        else:
            A.parent.right = B

        B.left = A
        A.parent = B

        A.height = 1 + max(A.left.height, A.right.height)
        B.height = 1 + max(B.left.height, B.right.height)

    def delete(self, node):
        """Delete a given node pointer from the tree and rebalance if in AVL mode."""
        if node is None or not node.is_real_node():
            return

        parent = node.parent

        if not node.left.is_real_node() and not node.right.is_real_node():
            if node.parent is None:
                self.root = self.virtual_node
            elif node == node.parent.left:
                node.parent.left = self.virtual_node
            else:
                node.parent.right = self.virtual_node

        elif not node.left.is_real_node():
            if node.parent is None:
                self.root = node.right
                node.right.parent = None
            elif node == node.parent.left:
                node.parent.left = node.right
                node.right.parent = node.parent
            else:
                node.parent.right = node.right
                node.right.parent = node.parent

        elif not node.right.is_real_node():
            if node.parent is None:
                self.root = node.left
                node.left.parent = None
            elif node == node.parent.left:
                node.parent.left = node.left
                node.left.parent = node.parent
            else:
                node.parent.right = node.left
                node.left.parent = node.parent

        else:
            successor = node.right
            while successor.left.is_real_node():
                successor = successor.left

            node.key = successor.key
            node.value = successor.value
            parent = successor.parent

            if successor.parent.left == successor:
                successor.parent.left = successor.right
            else:
                successor.parent.right = successor.right
            if successor.right.is_real_node():
                successor.right.parent = successor.parent

        self.tree_size -= 1

        # Return immediately for regular BST without maintaining node heights
        if not self.is_avl:
            return

        curr = parent
        while curr is not None and curr.is_real_node():
            curr.height = 1 + max(curr.left.height, curr.right.height)
            bf = curr.left.height - curr.right.height

            if abs(bf) == 2:
                if bf == 2:
                    left_bf = curr.left.left.height - curr.left.right.height
                    if left_bf >= 0:
                        self.right_rotation(curr)
                    else:
                        self.left_rotation(curr.left)
                        self.right_rotation(curr)
                else:
                    right_bf = curr.right.left.height - curr.right.right.height
                    if right_bf <= 0:
                        self.left_rotation(curr)
                    else:
                        self.right_rotation(curr.right)
                        self.left_rotation(curr)

            curr = curr.parent

    def avl_to_list(self):
        """Return a sorted list of (key, value) tuples via in-order traversal."""
        return self.avl_to_list_rec(self.root, [])

    def avl_to_list_rec(self, node, lst):
        if node is None or not node.is_real_node():
            return lst

        self.avl_to_list_rec(node.left, lst)
        lst.append((node.key, node.value))
        self.avl_to_list_rec(node.right, lst)
        return lst

    def size(self):
        """Return the number of items stored in the tree."""
        return self.tree_size

    def get_root(self):
        """Return the root node, or None if the tree is empty."""
        if not self.root.is_real_node():
            return None
        return self.root

    def get_height(self):
        """Return the height of the tree (-1 if empty). O(1) in AVL mode, O(n) in BST mode."""
        if not self.root.is_real_node():
            return -1

        if self.is_avl:
            return self.root.height

        return self._calc_height_rec(self.root)

    def _calc_height_rec(self, node):
        if node is None or not node.is_real_node():
            return -1
        return 1 + max(self._calc_height_rec(node.left), self._calc_height_rec(node.right))