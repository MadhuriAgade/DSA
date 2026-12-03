





class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None 

#Check empty
    def isempty(self):
        return self.top is None
    
# Add ticket
    def push(self,new_node):
        new_node.next = self.top
        self.top = new_node

#Cancel ticket
    def pop(self):
        if self.isempty():
            print("Stack is empty")
        else:
            temp = self.top
            self.top = self.top.next
            print("Cancelled ticket",temp.data)            

#Display tickets
    def print(self):
        if self.isempty():
            print("Stack is empty")
        else:
            print("Booked tickets")
            temp = self.top

            while temp:
                print(temp.data)
                temp = temp.next   

#Search ticket
    def search(self,value):
        temp = self.top

        while temp:
            if temp.data == value:
                print("Ticket found")
                return
            temp = temp.next
        print("Ticket not found")

#Count tickets
    def count(self):
        temp = self.top
        c = 0

        while temp:
            c = c + 1
            temp = temp.next
        print("Total booked tickets:",c)                


st = Stack()
st.push(Node(101))         
st.push(Node(102)) 
st.push(Node(103)) 
st.push(Node(104))    

st.print()
st.pop()
st.print()
st.search(102)
st.count()