from collections import deque


class Node:
    """One node of the binary tree."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def build_tree(value, last):
    """Build the tree from the project image.
    Node i has children 2i (left) and 2i+1 (right). 'last' is the biggest node number (31)."""
    if value > last:
        return None
    node = Node(value)
    node.left = build_tree(2 * value, last)
    node.right = build_tree(2 * value + 1, last)
    return node


def preorder(node, result):
    """Root, Left, Right"""
    if node is None:
        return
    result.append(node.value)       # visit the root FIRST
    preorder(node.left, result)
    preorder(node.right, result)


def inorder(node, result):
    """Left, Root, Right"""
    if node is None:
        return
    inorder(node.left, result)
    result.append(node.value)       # visit the root in the MIDDLE
    inorder(node.right, result)


def postorder(node, result):
    """Left, Right, Root"""
    if node is None:
        return
    postorder(node.left, result)
    postorder(node.right, result)
    result.append(node.value)       # visit the root LAST


def levelorder(root):
    """Row by row, using a queue (First In, First Out)."""
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()      # take from the FRONT
        result.append(node.value)
        if node.left is not None:
            queue.append(node.left)   # kids join the BACK
        if node.right is not None:
            queue.append(node.right)
    return result


# ---------- RUN THE PROGRAM ----------
root = build_tree(1, 31)

pre = []
preorder(root, pre)
print("Pre-order:  ", pre)

inn = []
inorder(root, inn)
print("In-order:   ", inn)

post = []
postorder(root, post)
print("Post-order: ", post)

print("Level-order:", levelorder(root))