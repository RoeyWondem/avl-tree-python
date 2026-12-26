import random
import unittest
from AVLTree import AVLTree


class TestAVLTree(unittest.TestCase):
    def setUp(self):
        self.T = AVLTree(True)

    def test_delete_root_two_children(self):
        """Edge case: deleting the root node when it has two children."""
        self.T.insert(50, "50")
        self.T.insert(30, "30")
        self.T.insert(70, "70")
        self.T.delete(self.T.search(50)[0])

        self.assertEqual(self.T.size(), 2, "Size should be 2 after deleting root")
        self.assertEqual(self.T.get_root().key, 70, "70 should be the new root (successor of 50)")

    def test_virtual_node_integrity(self):
        """Edge case: ensure deletion links to the shared virtual sentinel rather than None."""
        self.T.insert(10, "10")
        self.T.insert(5, "5")
        self.T.delete(self.T.search(5)[0])

        self.assertFalse(self.T.get_root().left.is_real_node(), "Left child must be virtual")
        self.assertIs(self.T.get_root().left, self.T.virtual_node, "Must point to the shared virtual_node in memory")

    def test_double_rotation_metrics(self):
        """Edge case: verify rotation count and root update after a double RL rotation."""
        self.T.insert(10, "10")
        self.T.insert(30, "30")
        node, st, rot, hc = self.T.insert(20, "20")

        self.assertEqual(rot, 2, "RL rotation should count as 2 rotations")
        self.assertEqual(self.T.get_root().key, 20, "20 should be the new root after RL rotation")

    def test_empty_tree_search_and_list(self):
        """Edge case: verify operations on an empty tree."""
        self.assertEqual(self.T.avl_to_list(), [], "Empty tree should return empty list")
        self.assertEqual(self.T.get_height(), -1, "Empty tree height must be -1")
        self.assertEqual(self.T.search(100)[1], 1, "Search time on empty tree must be 1")

    def test_stress_ascending_insertions(self):
        """Stress test: 100 ascending insertions should stay logarithmically balanced."""
        for i in range(1, 101):
            self.T.insert(i, str(i))

        self.assertTrue(self.T.get_height() <= 7, "Tree height is too large! Rotations failed.")
        self.assertEqual(self.T.size(), 100, "Size should be exactly 100")

    def test_stress_random_insert_delete(self):
        """Stress test: insert 200 random keys and delete half of them."""
        random.seed(42)
        keys = list(range(1, 201))
        random.shuffle(keys)

        for k in keys:
            self.T.insert(k, str(k))

        for k in keys[:100]:
            node, _ = self.T.search(k)
            self.T.delete(node)

        self.assertEqual(self.T.size(), 100, "Size should be exactly 100 after mass deletions")
        self.assertIsNotNone(self.T.search(keys[150])[0], "Remaining keys must be found")
        self.assertIsNone(self.T.search(keys[50])[0], "Deleted keys must return None")

    def test_avl_to_list_stress(self):
        """Stress test: verify in-order traversal returns strictly sorted keys."""
        random.seed(42)
        keys = random.sample(range(1, 1000), 50)
        for k in keys:
            self.T.insert(k, str(k))

        lst = self.T.avl_to_list()
        for i in range(len(lst) - 1):
            self.assertTrue(lst[i][0] < lst[i + 1][0], "AVL list is not strictly sorted!")


if __name__ == '__main__':
    unittest.main(verbosity=2)