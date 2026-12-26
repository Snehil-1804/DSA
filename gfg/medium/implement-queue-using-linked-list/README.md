# implement-queue-using-linked-list

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

_Description not available._

## Solution

**Language:** Python  
**Runtime:** 0.06 s  
**Memory:** N/A  
**Submitted:** 2026-12-26T09:07:40.675Z  

```py
''' Structure of Linked List Node
class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
'''

class myQueue:
    def __init__(self):
        # Initialize your data members
        self.front = None
        self.rear = None


    def isEmpty(self):
        # Return True if queue is empty, else False
        return self.front == None

    def enqueue(self, x):
        # Add element x to the rear
        if self.isEmpty():
            self.front = Node(x)
            self.rear = self.front
            return
        self.rear.next = Node(x)
        self.rear = self.rear.next

    def dequeue(self):
        # Remove the front element
        if self.isEmpty():
            return
        temp = self.front
        if self.rear == self.front:
            self.rear = None
            self.front = None
            del temp
            return
        self.front = self.front.next
        del temp

    def getFront(self):
        # Return front element
        # return -1 if empty
        return -1 if self.isEmpty() else self.front.data

    def size(self):
        # Return current size
        temp = self.front
        count = 0
        while temp:
            count += 1
            temp = temp.next
        return count
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/implement-queue-using-linked-list/1)