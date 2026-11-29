class MinStack:
# 5, 0, 2, -1
# 0, 1, 1, 3
    def __init__(self):
        self.stack = []
        self.min_val = 0
        self.min_index = 0

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append((val, 0))
            self.min_val = val
        else:
            self.stack.append((val, self.min_index))
            if self.min_val > val:
                self.min_val = val
                self.min_index = len(self.stack) - 1
        

    def pop(self) -> None:
        if self.min_index == len(self.stack) - 1:
            self.min_index = self.stack[-1][1]
            self.min_val = self.stack[self.min_index][0]
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.min_val
