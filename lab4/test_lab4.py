import unittest
from lab4 import *

class TestGenBinTree(unittest.TestCase):
    def test_height_None(self):
        self.assertIsNone(gen_bin_tree(height=0))
        self.assertIsNone(gen_bin_tree(height=-1))

    def test_height_one(self):
        tree = gen_bin_tree(height=1, root=42)
        self.assertEqual(
            tree,
            {'value': 42, 'left': None, 'right': None}
        )

    def test_default_values(self):
        tree = gen_bin_tree()

        self.assertEqual(tree['value'], 18)
        self.assertEqual(tree['left']['value'], 30)
        self.assertEqual(tree['right']['value'], 52)

        self.assertEqual(tree['left']['left']['value'], 66)
        self.assertEqual(tree['left']['right']['value'], 76)
        self.assertEqual(tree['right']['left']['value'], 132)
        self.assertEqual(tree['right']['right']['value'], 120)

    def test_None(self):
        tree = gen_bin_tree(
            height=None,
            root=None,
            left_leaf=None,
            right_leaf=None
        )
        default_tree = gen_bin_tree()

        self.assertEqual(tree, default_tree)

    def test_custom(self):
        tree = gen_bin_tree(
            height=3,
            root=1,
            left_leaf=lambda r: r + 1,
            right_leaf=lambda r: r + 2
        )

        self.assertEqual(tree['value'], 1)
        self.assertEqual(tree['left']['value'], 2)
        self.assertEqual(tree['right']['value'], 3)

        self.assertEqual(tree['left']['left']['value'], 3)
        self.assertEqual(tree['left']['right']['value'], 4)
        self.assertEqual(tree['right']['left']['value'], 4)
        self.assertEqual(tree['right']['right']['value'], 5)

        self.assertIsNone(tree['left']['left']['left'])
        self.assertIsNone(tree['left']['left']['right'])

    def test_full_binary_tree_structure(self):
        height = 4
        tree = gen_bin_tree(height=height)

        def check(node, level):
            self.assertIsNotNone(node)

            if level == height:
                self.assertIsNone(node['left'])
                self.assertIsNone(node['right'])
            else:
                self.assertIsNotNone(node['left'])
                self.assertIsNotNone(node['right'])
                check(node['left'], level + 1)
                check(node['right'], level + 1)

        check(tree, 1)

if __name__ == "__main__":
    unittest.main()