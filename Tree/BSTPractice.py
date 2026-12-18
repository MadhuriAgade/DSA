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

        while True:
            if data < current.data:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left

            elif data > current.data:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right

            else:
                print("Duplicate value are not allowed")
                return    
                
                
node = Node(50)
print(node.data)
print(node.left)
print(node.right)
       