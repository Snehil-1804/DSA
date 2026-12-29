# Queue Using Array

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Implement a **Queue** using an Array, where the size of the array, **n** is given. The Queue must support the following operations:

 **(i)** **enqueue(x):** Insert an element x at the rear of the queue. **(ii)**   **dequeue():** Remove the element from the front of the queue. **(iii)**   **getFront():** Return front element if not empty, else -1. **(iv)**   **getRear():**  Return rear element if not empty, else -1. **(v)**   **isEmpty():**  Return true if the queue is empty else return false. **(vi)**   **isFull():**  Return true if the queue is full else return false.

There will be a sequence of queries **queries[][]**. The queries are represented in numeric form:

- 1 x : Call enqueue(x)
- 2: Call dequeue()
- 3: Call getFront()
- 4: Call getRear()
- 5: Call isEmpty()
- 6: Call isFull()

You just have to implement the functions enqueue, dequeue, getFront, getRear, isEmpty and isFull and the driver code will handle the output.

 **Examples:** 

```
Input: n = 3, queries[][] = [[1, 5], [1, 3], [1, 4], [3], [2], [5], [4]]
Output: [5, false, 4]
Explanation: Queries on queue are as follows:
enqueue(5): Insert 5 at the rear of the queue.
enqueue(3): Insert 3 at the rear of the queue.
enqueue(4): Insert 4 at the rear of the queue.
getFront(): Return the front element i.e 5.
dequeue(): Remove the front element 5 from the queue.
isEmpty(): Return false as the queue is not empty.
getRear(): Return the rear element i.e 4.
``` ```
Input: n = 2, queries[][] = [[4], [1, 3], [1, 7], [6]]
Output: [-1, true]
Explanation: Queries on queue are as follows:
getRear(): As the queue is empty return -1.
enqueue(3): Insert 3 at the rear of the queue.
enqueue(7): Insert 7 at the rear of the queue.
isFull(): Return true as the queue is full i.e containing 2 elements.
```

## Solution

**Language:** Python  
**Runtime:** 0.04 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T13:58:08.904Z  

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