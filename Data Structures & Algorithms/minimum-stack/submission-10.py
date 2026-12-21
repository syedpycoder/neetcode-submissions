class MinStack:

    def __init__(self):
        self.stack = []
       
       
    def push(self, val: int) -> None:
        if self.stack:
            lastVal = self.stack[-1][1]
            currentMin = min(val, lastVal)
            self.stack.append((val, currentMin))
        else:
            self.stack.append((val, val))    
                 
    
    def pop(self) -> None:
        return self.stack.pop()
       
       
    def top(self) -> int:
        return self.stack[-1][0]
       
        
    def getMin(self) -> int:
        return self.stack[-1][1]
       
       
       
        
        
