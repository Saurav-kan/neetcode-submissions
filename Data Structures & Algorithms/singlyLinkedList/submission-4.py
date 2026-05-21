class LinkedList:
    
    def __init__(self):
        self.head = None
        self.size =0
    
    def get(self, index: int) -> int:
        if (self.size <= index):
            return -1
            
        x = self.head
        for i in range(index):
            x = x.getNext()
        return x.val

    def insertHead(self, val: int) -> None:
        if(self.head == None):
            self.head = self.Node(val, None)
        else:
            nNode= self.Node(val, self.head)
            self.head = nNode
        self.size += 1
        

    def insertTail(self, val: int) -> None:
        if(self.head == None):
            self.head = self.Node(val, None)
        else:
            x = self.head
            for i in range(self.size -1):
                x = x.getNext()
            nNode= self.Node(val, None)
            x.next =nNode
        self.size +=1
        

    def remove(self, index: int) -> bool:
        if index >= self.size:
            return False
        if index == 0:
            self.head = self.head.getNext()
        else:
            curNode = self.head
            for _ in range(index - 1):
                curNode = curNode.getNext()
            curNode.setNext(curNode.getNext().getNext())
        self.size -= 1
        return True

    def getValues(self) -> List[int]:
        x = []
        cNode = self.head
        if(self.head != None):
            while(cNode != None ):
                x.append(cNode.getVal())
                cNode = cNode.next
        return x

    class Node:
        def __init__(self, val: int, node ):
            self.val = val
            self.next = node

        def setVal(self, val: int)->None:
            self.val = val
        
        def setNext(self, node)->None:
            self.next = node

        def getVal(self)->int:
            return self.val

        def getNext(self):
            return self.next
        
