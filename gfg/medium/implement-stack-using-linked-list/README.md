# implement-stack-using-linked-list

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

_Description not available._

## Solution

**Language:** Python  
**Runtime:** 0.04 s  
**Memory:** N/A  
**Submitted:** 2026-12-23T16:23:08.821Z  

```py
''' Structure of linked list Node
 class Node:
    def __init__(self, val):
        self.data = val
        self.next = None 
'''
class myStack:

    def __init__(self):
        self.top = None
        self.count = 0

    def isEmpty(self):
        return self.top is None

    def push(self, x):
        new_node = Node(x)
        new_node.next = self.top
        self.top = new_node
        self.count += 1

    def pop(self):
        if self.isEmpty():
            return -1

        value = self.top.data
        self.top = self.top.next
        self.count -= 1
        return value

    def peek(self):
        if self.isEmpty():
            return -1

        return self.top.data

    def size(self):
        return self.count
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/implement-stack-using-linked-list/1)