class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None

class MyHashMap:
    def __init__(self):
        self.dt = [ListNode(0, 0) for i in range(10 ** 4)]

    def put(self, key: int, value: int) -> None:
        index = key % len(self.dt)
        node = self.dt[index]
        while node.next:
            if node.next.key == key:
                node.next.val = value
                return
            node = node.next
        node.next = ListNode(key, value)

    def get(self, key: int) -> int:
        index = key % len(self.dt)
        node = self.dt[index]
        while node.next:
            if node.next.key == key:
                return node.next.val
            node = node.next
        return -1

    def remove(self, key: int) -> None:
        index = key % len(self.dt)
        node = self.dt[index]
        while node.next:
            if node.next.key == key:
                node.next = node.next.next
                return
            node = node.next
# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)