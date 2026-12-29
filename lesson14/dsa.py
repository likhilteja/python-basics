from collections import deque

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

# 1. Insert into a BST (duplicates go right)
def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root

# 2. Inorder (left, node, right) gives sorted order
def inorder(root):
    if root:
        inorder(root.left)
        print(root.value, end=" ")
        inorder(root.right)

# 3. Height: number of levels
def height(root):
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))

# 4. Level order, using a queue
def level_order(root):
    queue = deque([root] if root else [])
    while queue:
        node = queue.popleft()
        print(node.value, end=" ")
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

root = None
for v in [50, 30, 70, 20, 40]:
    root = insert(root, v)

inorder(root)        # 20 30 40 50 70
print()
print(height(root))  # 3
level_order(root)    # 50 30 70 20 40

