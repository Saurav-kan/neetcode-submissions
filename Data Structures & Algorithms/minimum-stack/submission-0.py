class MinStack:

    def __init__(self):
        # Set min default to largest value replaced by first element
        # self.min = float("inf")
        self.slist = []
        self.sortedList = []
        #Assuimg we cant use a minheap
        

    def push(self, val: int) -> None:
        self.slist.append(val)
        if(self.sortedList):
            self.sortedList.append(min(val, self.sortedList[-1]))
        else:
            self.sortedList.append(val)
        
        

    def pop(self) -> None:
        self.slist.pop()
        self.sortedList.pop()
        

    def top(self) -> int:
        return self.slist[-1]
        

    def getMin(self) -> int:
        return self.sortedList[-1]

        

        
