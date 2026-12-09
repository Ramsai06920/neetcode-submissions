class MinStack:

    def __init__(self):
        self.stack = []
        self.stack1 =[]

    def push(self, val: int) -> None:
        self.stack.append(val)
        val = min(val, self.stack1[-1] if self.stack1 else val)
        self.stack1.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.stack1.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.stack1[-1]
        
