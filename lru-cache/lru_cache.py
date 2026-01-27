from node import Node

class LruCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.first = Node(0, 0)
        self.last = Node(0, 0)
        self.first.next = self.last
        self.last.prev = self.first
        self.count = 0

    def put(self, key: int, value: int):
        if key in self.cache:
            self.remove(self.cache[key])
            self.count -= 1

        new_node = Node(key, value)
        self.insert(new_node)
        self.cache[key] = new_node
        self.count += 1

        if self.count > self.capacity:
            to_remove = self.first.next
            del self.cache[to_remove.key]
            self.remove(to_remove)
            self.count -= 1



    def get(self, key: int):
        if key not in self.cache:
            return None

        cur_node = self.cache[key]
        self.remove(cur_node)
        self.insert(cur_node)
        return cur_node.value

    def remove(self, node: Node):
        before = node.prev
        after = node.next
        before.next = after
        after.prev = before

    def insert(self, node: Node):
        before_last = self.last.prev
        before_last.next = node
        node.next = self.last
        node.prev = before_last
        self.last.prev = node
    
