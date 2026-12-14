class MinStack:

    def __init__(self):
        self.minStack = deque()

    def push(self, value: int) -> None:
        if not self.minStack:
            self.minStack.append((value, value))
        else:
            if value > self.minStack[-1][1]:
                self.minStack.append((value, self.minStack[-1][1]))
            else:
                self.minStack.append((value, value))

    def pop(self) -> None:
        return self.minStack.pop()[0]

    def top(self) -> int:
        return self.minStack[-1][0]

    def getMin(self) -> int:
        return self.minStack[-1][1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()`         `