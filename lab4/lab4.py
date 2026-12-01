def gen_bin_tree(height=5, root=18, left_leaf=lambda r: (r - 8) * 3, right_leaf=lambda r: (r + 8) * 2):
    if height is None: height = 5
    if root is None: root = 18
    if left_leaf is None: left_leaf = lambda r: (r - 8) * 3
    if right_leaf is None: right_leaf = lambda r: (r + 8) * 2

    if height <= 0:
        return None

    tree = {'value': root, 'left': None, 'right': None}
    stack = [(tree, 1)]
    while stack:
        node, level = stack.pop()
        if level < height:
            left_val  = left_leaf(node['value'])
            right_val = right_leaf(node['value'])
            node['left']  = {'value': left_val,  'left': None, 'right': None}
            node['right'] = {'value': right_val, 'left': None, 'right': None}
            stack.append((node['left'],  level + 1))
            stack.append((node['right'], level + 1))
    return tree


def print_tree(node, level=0, tag="Root"):
    if node is None:
        return
    print("    " * level + f"{tag}: {node['value']}")
    print_tree(node['left'],  level + 1, "L")
    print_tree(node['right'], level + 1, "R")


if __name__ == "__main__":
    tree = gen_bin_tree()
    print_tree(tree)
