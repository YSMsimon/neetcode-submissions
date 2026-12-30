class StockSpanner:

    def __init__(self):
        self.stack = []


    def next(self, price: int) -> int:
        cur_sum = 1
        while self.stack and self.stack[-1][0] <= price:
            prev_price, prev_count = self.stack.pop()
            cur_sum += prev_count
        self.stack.append((price, cur_sum))

        return cur_sum

# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)