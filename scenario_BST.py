
# Q.1 E-Commerce Product Search System
# Binary Search Tree (BST)

# Creating a node
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Inserting a product ID into BST
def insert(root, data):
    if root is None:
        return Node(data)

    if data < root.data:
        root.left = insert(root.left, data)
    elif data > root.data:
        root.right = insert(root.right, data)

    return root


# Inorder Traversal (Ascending Order)
def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


# Preorder Traversal
def preorder(root):
    if root is not None:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)


# Postorder Traversal
def postorder(root):
    if root is not None:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")


# Searching for a product ID
def search(root, key):
    if root is None:
        return False

    if root.data == key:
        return True
    elif key < root.data:
        return search(root.left, key)
    else:
        return search(root.right, key)


# Finding minimum value
def find_min(root):
    if root is None:
        return None

    while root.left is not None:
        root = root.left

    return root.data


# Finding maximum value
def find_max(root):
    if root is None:
        return None

    while root.right is not None:
        root = root.right

    return root.data


# Finding minimum node for deletion
def min_node(root):
    while root.left is not None:
        root = root.left

    return root


# Deleting a product ID
def delete(root, key):
    if root is None:
        return None

    if key < root.data:
        root.left = delete(root.left, key)

    elif key > root.data:
        root.right = delete(root.right, key)

    else:
        # Case 1: No child
        if root.left is None and root.right is None:
            return None

        # Case 2: One child
        elif root.left is None:
            return root.right

        elif root.right is None:
            return root.left

        # Case 3: Two children
        temp = min_node(root.right)
        root.data = temp.data
        root.right = delete(root.right, temp.data)

    return root


# Main Program

root = None

# Insert product IDs
product_ids = [150, 100, 200, 75, 125, 175, 250, 60, 90, 110]

for product in product_ids:
    root = insert(root, product)

print("Inorder Traversal (Ascending Order):")
inorder(root)

print("\n\nSearching for Product ID 175:")
if search(root, 175):
    print("Product ID 175 exists.")
else:
    print("Product ID 175 does not exist.")

print("\nDeleting Product ID 100...")
root = delete(root, 100)

print("\nInorder Traversal after Deletion:")
inorder(root)

print("\n\nPreorder Traversal:")
preorder(root)

print("\n\nPostorder Traversal:")
postorder(root)

print("\n\nMinimum Product ID:", find_min(root))
print("Maximum Product ID:", find_max(root))
