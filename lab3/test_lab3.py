import unittest
from lab3 import gen_bin_tree


class TestGenBinTree(unittest.TestCase):

    def test_height_zero_returns_none(self):
        self.assertIsNone(gen_bin_tree(height=0))

    def test_negative_height_returns_none(self):
        self.assertIsNone(gen_bin_tree(height=-1))
        self.assertIsNone(gen_bin_tree(height=-100))

    def test_height_one_single_node(self):
        tree = gen_bin_tree(height=1, root=18)
        self.assertEqual(tree["value"], 18)
        self.assertIsNone(tree["left"])
        self.assertIsNone(tree["right"])

    def test_height_one_custom_root(self):
        tree = gen_bin_tree(height=1, root=100)
        self.assertEqual(tree["value"], 100)
        self.assertIsNone(tree["left"])
        self.assertIsNone(tree["right"])

    def test_return_type_is_dict(self):
        tree = gen_bin_tree(height=1)
        self.assertIsInstance(tree, dict)


    def test_height_two_structure_and_values(self):
        tree = gen_bin_tree(height=2, root=18)
        self.assertEqual(tree["value"], 18)
        self.assertEqual(tree["left"]["value"], 30)
        self.assertEqual(tree["right"]["value"], 52)
        for child in (tree["left"], tree["right"]):
            self.assertIsNone(child["left"])
            self.assertIsNone(child["right"])

    def test_height_three_values(self):
        tree = gen_bin_tree(height=3, root=18)
        self.assertEqual(tree["left"]["left"]["value"], 66)
        self.assertEqual(tree["left"]["right"]["value"], 76)
        self.assertEqual(tree["right"]["left"]["value"], 132)
        self.assertEqual(tree["right"]["right"]["value"], 120)

    def test_depth_five_level_values(self):
        tree = gen_bin_tree()
        node = tree
        for _ in range(4):
            node = node["left"]
        self.assertEqual(node["value"], 498)

        # Путь П-П-П-П: 18 -> 52 -> 120 -> 256 -> 528
        node = tree
        for _ in range(4):
            node = node["right"]
        self.assertEqual(node["value"], 528)

        # Путь Л-П-Л-П: 18 -> 30 -> 76 -> 204 -> 424
        node = tree
        for direction in ("left", "right", "left", "right"):
            node = node[direction]
        self.assertEqual(node["value"], 424)

    def test_custom_leaf_functions(self):
        left = lambda r: r + 1
        right = lambda r: r - 1
        tree = gen_bin_tree(height=2, root=10, left_leaf=left, right_leaf=right)
        self.assertEqual(tree["value"], 10)
        self.assertEqual(tree["left"]["value"], 11)
        self.assertEqual(tree["right"]["value"], 9)

    def test_partial_custom_left_only(self):
        left = lambda r: r * 10
        tree = gen_bin_tree(height=2, root=1, left_leaf=left)
        self.assertEqual(tree["left"]["value"], 10)   # 1 * 10
        self.assertEqual(tree["right"]["value"], 18)  # (1 + 8) * 2 — дефолт

    def test_partial_custom_right_only(self):
        right = lambda r: r - 100
        tree = gen_bin_tree(height=2, root=18, right_leaf=right)
        self.assertEqual(tree["left"]["value"], 30)   # (18 - 8) * 3 — дефолт
        self.assertEqual(tree["right"]["value"], -82) # 18 - 100

    def test_custom_root_affects_children(self):
        tree = gen_bin_tree(height=2, root=0)
        self.assertEqual(tree["left"]["value"], -24)
        self.assertEqual(tree["right"]["value"], 16)

    def test_negative_root(self):
        tree = gen_bin_tree(height=2, root=-10)
        self.assertEqual(tree["value"], -10)
        self.assertEqual(tree["left"]["value"], -54)
        self.assertEqual(tree["right"]["value"], -4)

if __name__ == "__main__":
    unittest.main()