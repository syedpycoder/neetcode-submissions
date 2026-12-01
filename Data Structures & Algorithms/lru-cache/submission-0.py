class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.order = []
        
    def get(self, key: int) -> int:

        if key in self.cache:
            self.order.remove(key)
            self.order.append(key)
            return self.cache[key]
        return -1    
        
    
    def put(self, key: int, value: int) -> None:

        if key not in self.cache:
            if len(self.cache) >= self.capacity:
                leastUsed = self.order.pop(0)
                del self.cache[leastUsed]   
            self.cache[key] = value
        else:
            self.order.remove(key)
            self.cache[key] = value 
        self.order.append(key)           
            
        
