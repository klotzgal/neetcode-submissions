class Node:
    def __init__(self, val=0, key=0, next=None, prev=None) -> None:
        self.val = val
        self.key = key
        self.next = next
        self.prev = prev
    
    def __repr__(self) -> str:
        return f'|{self.key}, {self.val}|'

class LRUCache:

    def __init__(self, capacity: int):
        self.head = Node()
        self.tail = Node()
        self.cap = capacity
        self.tail.prev = self.head
        self.head.next = self.tail
        self.d = {}
        

    def get(self, key: int) -> int:
        node = self.d.get(key)
        if node is None:
            return -1

        self._update_mru(node)

        return node.val

    def put(self, key: int, value: int) -> None:
        exist_node = self.d.get(key)
        if exist_node:
            exist_node.val = value
            self._update_mru(exist_node)
            return

        node = Node(val=value, key=key, next=self.head.next, prev=self.head)
        self.head.next.prev, self.head.next = node, node
        self.d[key] = node

        if self.cap > 0:
            self.cap -= 1
        else:
            node = self.tail.prev
            self.tail.prev, node.prev.next = node.prev, node.next
            self.d.pop(node.key)

    def _update_mru(self, node):
        if node.prev != self.head:
            node.next.prev, node.prev.next = node.prev, node.next
            node.next, node.prev = self.head.next, self.head
            self.head.next.prev, self.head.next = node, node





