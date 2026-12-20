class MyQueue:

    def __init__(self):
        self.stackIn = []
        self.stackOut = []
        

    def push(self, x: int) -> None:
        self.stackIn.append(x)
        

    def pop(self) -> int:
        if not self.stackOut:
            while self.stackIn:
                self.stackOut.append(self.stackIn.pop(0))
        return self.stackOut.pop(0)         

    def peek(self) -> int:
        if not self.stackOut:
            while self.stackIn:
                self.stackOut.append(self.stackIn.pop(0))
        return self.stackOut[0]        
        

    def empty(self) -> bool:
        if self.stackOut or self.stackIn:
            return False
        return True    
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()