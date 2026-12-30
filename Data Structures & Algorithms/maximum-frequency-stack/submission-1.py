class FreqStack:

    def __init__(self):
        self.maxx = 0
        self.cnt_table = {}
        self.ct = {}

    def push(self, val: int) -> None:
        if val not in self.ct:
            self.ct[val] = 0
        self.ct[val] += 1
        cur_cnt = self.ct[val]
        
        self.maxx = max(self.maxx, cur_cnt)

        if cur_cnt not in self.cnt_table:
            self.cnt_table[cur_cnt] = []
        self.cnt_table[cur_cnt].append(val)

    def pop(self) -> int:
        cur_val = self.cnt_table[self.maxx].pop()
        self.ct[cur_val] -= 1

        if not self.cnt_table[self.maxx]:
            self.cnt_table.pop(self.maxx)
            self.maxx -= 1
        
        return cur_val


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()