class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self,data):
        new_node = Node(data)

        if self.root is None:
            self.root = new_node
            return

        current = self.root    
