class BSTNode:
    def __init__(self,data):
        self.data=data
        self.leftChild=None
        self.rightChild=None


def insertNode(rootNode, nodeValue):
    if rootNode.data ==None:
        rootNode.data =nodeValue
    elif nodeValue <=rootNode.data:
        if rootNode.leftChild is None:
            rootNode.leftChild =BSTNode(nodeValue)
        else:
            insertNode(rootNode.leftChild,nodeValue)
    else:
        if rootNode.rightChild is None:
             rootNode.rightChild =BSTNode(nodeValue)
        else:
            insertNode(rootNode.rightChild,nodeValue)

#----------------------------------------------------------------------------------------------------------------------#

def preOrderTraversal(rootNode):
    if not rootNode:
        return 
    print(rootNode.data,end=" ")
    preOrderTraversal(rootNode.leftChild)
    preOrderTraversal(rootNode.rightChild)
    
def InOrderTraversal(rootNode):
    if not rootNode:
        return 
    
    InOrderTraversal(rootNode.leftChild)
    print(rootNode.data,end=" ")
    InOrderTraversal(rootNode.rightChild)

def PostOrderTraversal(rootNode):
    if not rootNode:
        return 
    
    PostOrderTraversal(rootNode.leftChild)
    PostOrderTraversal(rootNode.rightChild)
    print(rootNode.data,end=" ")
    
   #----------------------------------------------------------------------------------------------------------------------#


def searchNode(rootNode,nodeValue):
    if rootNode.data ==nodeValue:
        print("The Value is Found")
    elif nodeValue< rootNode.data:
        if rootNode.leftChild ==None:
            print("Value not Found")

        elif rootNode.leftChild ==nodeValue:
            print("The Value is Found")
        else:
            searchNode(rootNode.leftChild,nodeValue)
    elif nodeValue> rootNode.data:
        if rootNode.rightChild ==None:
            print("Value not Found")
        elif rootNode.rightChild ==nodeValue:
                print("The Value is Found")
        else:
            searchNode(rootNode.leftChild,nodeValue)  
    else:
        print("Value Not Found")



newBST =BSTNode(None)
insertNode(newBST,70)
insertNode(newBST,50)
insertNode(newBST,90)
insertNode(newBST,30)
insertNode(newBST,60)
insertNode(newBST,80)
insertNode(newBST,100)
insertNode(newBST,20)
insertNode(newBST,40)
preOrderTraversal(newBST)
print()
InOrderTraversal(newBST)
print()
PostOrderTraversal(newBST)
print()
searchNode(newBST,20)
print()
searchNode(newBST,22)
