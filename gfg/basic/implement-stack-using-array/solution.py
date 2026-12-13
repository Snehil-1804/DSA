class myStack:
    def __init__(self, n):
        # Define Data Structures
        self.n=n
        self.stack=[0]*n
        self.top=-1
    
    def isEmpty(self):
        # Check if stack is empty
        return self.top == -1
    
    def isFull(self):
        # Check if stack is full
        return self.top==self.n-1
    
    def push(self, x):
        if self.isFull():
            return
        self.top += 1
        self.stack[self.top] = x

    
    def pop(self):
        if self.isEmpty():
            return -1
        x = self.stack[self.top]
        self.top -= 1
        return x

    
    def peek(self):
        if self.isEmpty():
            return -1
        return self.stack[self.top]