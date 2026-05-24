class Node:
    def __init__(self,value=None):
        self.value =value
        self.next =None
class LinkedList:
    def __init__(self):
        self.head =None
class Stack:
    def __init__(self):
        self.LinkedList=LinkedList()

    def __iter__(self):
        currNode =self.head
        while currNode:
            yield currNode
            currNode=currNode.next


    def __str__(self):
        values= [str(x.value)for x in self.LinkedList]
        return '\n'.join(values)

    def isEmpty(self):
        if self.LinkedList.head ==None:
            return True
        else:
            return False
    def push(self,value):
        node=Node(value)
        node.next =self.LinkedList.head
        self.LinkedList.head=node
    def pop(self,value):
        if self.isEmpty():
            return "There is no value in the stack"
        else:
            nodeValue =self.LinkedList.head.value
            self.LinkedList.head ==self.LinkedList.head.next
            return nodeValue
    
       
customStack =Stack()
customStack.push(1)
customStack.push(2)
customStack.push(3)
print(customStack)
customStack.pop(3)
print(customStack)

