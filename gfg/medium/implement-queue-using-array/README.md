# implement-queue-using-array

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

_Description not available._

## Solution

**Language:** Python  
**Runtime:** 0.04 s  
**Memory:** N/A  
**Submitted:** 2026-12-16T13:40:10.947Z  

```py
class myQueue:
    def __init__(self, n):
        # Define Data Structures
        self.capacity=n
        self.queue=[0]*n
        self.first=0
        self.last=0
        self.count=0

    
    def isEmpty(self):
        # Check if queue is empty
        return self.count==0

    
    def isFull(self):
        # Check if queue is full
        return self.count==self.capacity

    
    def enqueue(self, x):
        # Enqueue
        if not self.isFull():
            self.queue[self.last]=x
            self.last=(self.last+1)%self.capacity
            self.count+=1
            return True
        return False

    
    def dequeue(self):
        # Dequeue
        if not self.isEmpty():
            item=self.queue[self.first]
            self.first=(self.first+1)%self.capacity
            self.count-=1
            return item
        return -1

    
    def getFront(self):
        # Get front element
        if not self.isEmpty():
            return self.queue[self.first]
        return -1
       
    
    def getRear(self):
        # Get rear element 
        if not self.isEmpty():
            return self.queue[(self.last-1)%self.capacity]
        return -1
        
        
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/implement-queue-using-array/1)