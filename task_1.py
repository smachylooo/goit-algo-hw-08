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

def find_min(root):
    if root is None:
        return None

    current = root
    while current.left is not None:
        current = current.left

    return current.value

if __name__ == "__main__":
    values = [20, 10, 30, 5, 15, 25, 35]

    root = None
    for value in values:
        root = insert(root, value)

    print("Найменше значення в дереві:", find_min(root))