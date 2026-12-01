class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.dummyHead = Node(0, 0) # head -> MRU
        self.dummyTail = Node(0, 0) # LRU -> tail
        self.dummyHead.next = self.dummyTail
        self.dummyTail.prev = self.dummyHead

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def addMRU(self, node):
        node.next = self.dummyHead.next
        node.prev = self.dummyHead
        self.dummyHead.next.prev = node
        self.dummyHead.next = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        self.remove(self.cache[key])
        self.addMRU(self.cache[key])
        return self.cache[key].val
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].val = value
            self.remove(self.cache[key])
            self.addMRU(self.cache[key])
        
        else:
            self.cache[key] = Node(key, value)
            self.addMRU(self.cache[key])
            if len(self.cache) > self.capacity:
                lru = self.dummyTail.prev
                del self.cache[lru.key]
                self.remove(self.dummyTail.prev)
