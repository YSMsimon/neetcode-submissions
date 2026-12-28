class StockSpanner:
    def __init__(self):
        self.stack = []
        self.index = 0
    def next(self, price: int) -> int:
        if self.stack and self.stack[-1][0] <= price:
            while self.stack and self.stack[-1][0] <= price:
                p, idx = self.stack.pop()
            self.stack.append((price, idx))
            self.index += 1
            return self.index - idx
        else:
            self.stack.append((price, self.index))
            self.index += 1
            return 1

# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)