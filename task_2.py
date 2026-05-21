class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)

    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)

    return root

def tree_sum(root):
    if root is None:
        return 0

    return root.value + tree_sum(root.left) + tree_sum(root.right)

if __name__ == "__main__":
    values = [20, 10, 30, 5, 15, 25, 35]
    root = None
    for value in values:
        root = insert(root, value)

    print("Сума всіх значень у дереві:", tree_sum(root))