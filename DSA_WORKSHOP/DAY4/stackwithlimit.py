#Stack Implementation without size limit
#1.list/array
#2.linkedlist
import sys
class Stack:
    
    def __init__(self,size):
        self.myStack=[]
        self.stackSize = size
    def isFull(self):
        if len(self.mystack) == self.stackSize:
            return True
        else:
            return False
    def push(self,value):
        self.myStack.append(value)
        print("Element push") 
    def display(self):
        print(self.myStack) 
    def isEmpty(self):
        if self.myStack == []:
            return True
        else:
            return False
    def pop(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
            print(self.myStack.pop())
    def peek(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            print(self.myStack[-1])   
    def deleteStack(self):
        self.myStack =None  
size = int(input("Enter the size of stack:"))               
print("Stack has created:")
obj = Stack()
while True:
     
     
    print("1. Push Operation :")
    print("2. Display Stack :")
    print("3. Pop Operation :")
    print("4. Peek Operation :")
    print("5. Delete Stack")
    print("6. Stack Full")
    print("7. Exit")
    choice =int(input("Enter your choice:"))
    if choice == 1:
        value = int(input("Enter value to push in stack :"))
        obj.push(value)
    elif choice ==2:
        obj.display()
    elif choice ==3:
        obj.pop() 
    elif choice ==4:
        obj.peek() 
    elif choice ==5:
        obj.deleteStack() 
    elif choice ==6:
        obj.isFull()      
    else:
        sys.exit()

