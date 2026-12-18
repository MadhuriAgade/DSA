class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None
n1 = Node(15)

class BST:
    def __init__(self):
        self.root = None
    # def insert(self,new_node):
    #     if self.root is None:
    #         self.root = new_node.data
    #         return
    # # def display(self):    
    def insert(self,data):
        new_node = Node(data)
       
        if self.root is None: #Checks the node's root value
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
                print("Duplicate values are not allowed")
                return
    def search (self,data):
        current = self.root

        while current is not None:
            if data == current.data:
                return

            elif data < current.data:
                return

            else:
                return

    
b1 = BST()
b1.insert(Node(11))
b1.insert(Node(14))
b1.insert(Node(10))
b1.insert(Node(18))
b1.insert(Node(12))
print("Node root value :",n1.data)  
print("Node right :",n1.right)
print("Node left :",n1.left)    
print(b1.root)  