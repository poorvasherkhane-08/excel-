# Create a new node

def create_node(data):
    return {
        "data": data,
        "left": None,
        "right": None
    }


# Insert a node into BST

def insert(root, data):

    if root is None:
        return create_node(data)

    if data < root["data"]:
        root["left"] = insert(root["left"], data)

    else:
        root["right"] = insert(root["right"], data)

    return root


# Post-order Traversal: Left → Right → Root

def postorder(root):

    if root:
        postorder(root["left"])
        postorder(root["right"])
        print(root["data"], end=" ")


# Build the tree

root = None

values = [50, 30, 70, 20, 40, 60, 80]

for val in values:
    root = insert(root, val)


# Perform post-order traversal

print("Post-order Traversal:")

postorder(root)