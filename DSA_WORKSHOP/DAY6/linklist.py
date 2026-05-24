class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

#-------------------------------------------------------------------------------------#
        
class LinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
        
    def addNode(self,value):
        self.node =Node(value)
        if self.head is None:
            self.head=self.node
            self.tail=self.node
        else:
            self.tail.next=self.node
            self.tail=self.node

    def display(self):
        current = self.head

        while current is not None:
            print(current.data, "->", end=" ")
            current = current.next

    print("None")

    def addNodeBeginning(self,value):
        self.node =Node(value)
        if self.head is None:
            self.head=self.node
            self.tail=self.node
        else:
            self.node.next=self.head
            self.head=self.node

    def addNodeBetween(self,value,position):
        node =Node(value)
        if self.head is None:
            self.head=node
            self.tail=node
        elif position ==0:
            node.next =self.head
            self.head=node
        else:
            temp =self.head
            for _ in range(position-1):
                temp =temp.next
            node.next = temp.next
            temp.next =node


        
        


        




#-------------------------------------------------------------------------------------#


if __name__=="__main__":
    object =LinkedList()
    #Menu driven Options
    while True:
        print("1. Add Node Linkedlist :")
        print("2. Add Node in the Beginning :")
        print("3. Add Node in the Between:")
        print("4. Add Node in the End :")
        print("5. Display Linkedlist :")
        print("6. Exit :")
        ch = int(input("Enter your choice :"))
        if ch==1:
            value=int(input("Enter the value :"))
            object.addNode(value)
            print("Node added successfully")
        elif ch==2:
            print("Adding Node in the Beginning :")
            value=int(input("Enter the value :"))
            object.addNodeBeginning(value)
            print("Node added successfully")
        elif ch==3:
            value=int(input('Enter value of the node'))
            position=int(input('Enter position after whic node to be inserted:'))
            object.addNodeBetween(value,position)


        elif ch==5:
            object.display()
            print('Node is displayed:')

