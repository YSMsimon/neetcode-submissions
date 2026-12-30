class FreqStack:

    def __init__(self):
        self.hash_map = {}
        self.maxx = 0
        self.stack = {}

    def push(self, val: int) -> None:
        if val in self.hash_map:
            count_of_val = self.hash_map[val] + 1
        else:
            self.hash_map[val] = 0
            count_of_val = 1
        self.hash_map[val] += 1
    
        if count_of_val > self.maxx:
            self.maxx = count_of_val
        
        if self.maxx not in self.stack:
            self.stack[self.maxx] = []
        self.stack[count_of_val].append(val)
    
    def pop(self) -> int:
        val = self.stack[self.maxx].pop()
        self.hash_map[val] -= 1
        if not self.stack[self.maxx]:
            self.maxx -= 1
        return val


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()