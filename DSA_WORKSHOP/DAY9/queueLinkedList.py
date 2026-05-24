class Node:
    def __init__(self,value):
        self.value =value
        self.next =None
class LinkedList:
    def __init__(self):
        self.head =None
        self.tail= None
    def __iter__(self):
        currNode =self.head
        while currNode:
            yield currNode
            currNode=currNode.next
class Queue:
    def __init__(self):
        self.LinkedList=LinkedList()
    
    def __str__(self):
        values= [str(x.value)for x in self.LinkedList]
        return '  '.join(values)
    def enqueue(self,value):
        newNode =Node(value)
        if self.LinkedList.head==None:
            self.LinkedList.head=newNode
            self.LinkedList.tail=newNode
        else:
            self.LinkedList.tail.next=newNode
            self.LinkedList.tail=newNode
    def isEmpty(self):
        if self.Linkedlist.head ==None:
            return True
        else:
            return False
    def dequeue(self):
        if self.isEmpty():
            return"There is not any node in the queue"
        else:
            tempNode =self.LinkedList.head
            if self.LinkedList.head == self.LinkedList.tail:
                self.LinkedList.head=None
                self.LinkedList.tail=None
            else:
                self.LinkedList.head == self.LinkedList.head.next
            return tempNode
    def peek(self):
        if self.isEmpty():
            print("=====Queue is Empty=====")
        else:
            print(self.LinkedList.head)
     
    def delete(self):
        self.LinkedList.head =None
        self.LinkedList.tail =None


custQueue =Queue()
custQueue.enqueue(1)
custQueue.enqueue(2)
custQueue.enqueue(3)
print(custQueue)
print("Display top value:")
print(custQueue.peek())
print("Delete FIFO")
print(custQueue.dequeue())
