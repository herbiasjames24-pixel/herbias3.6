"""
Assessment 3.6: DFS Methods in Tree
Name: JAMES HERBIAS
Run in PyCharm: right-click this file > Run 'dfs_tree'
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def build_tree(letters):
    """Build a binary tree level by level, left to right."""
    nodes = [Node(ch) for ch in letters]
    for i, node in enumerate(nodes):
        left, right = 2 * i + 1, 2 * i + 2
        if left < len(nodes):
            node.left = nodes[left]
        if right < len(nodes):
            node.right = nodes[right]
    return nodes[0]


def preorder(node, result):
    """Root -> Left -> Right"""
    if node:
        result.append(node.data)
        preorder(node.left, result)
        preorder(node.right, result)


def inorder(node, result):
    """Left -> Root -> Right"""
    if node:
        inorder(node.left, result)
        result.append(node.data)
        inorder(node.right, result)


def postorder(node, result):
    """Left -> Right -> Root"""
    if node:
        postorder(node.left, result)
        postorder(node.right, result)
        result.append(node.data)


def main():
    name = "JAMESHERBIAS"
    root = build_tree(name)

    pre, ino, post = [], [], []
    preorder(root, pre)
    inorder(root, ino)
    postorder(root, post)

    print("DFS Methods in Binary Tree")
    print("Name:", name)
    print()
    print("Preorder  (Root -> Left -> Right):", " -> ".join(pre))
    print("Inorder   (Left -> Root -> Right):", " -> ".join(ino))
    print("Postorder (Left -> Right -> Root):", " -> ".join(post))


if __name__ == "__main__":
    main()
