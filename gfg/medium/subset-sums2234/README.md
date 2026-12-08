# Subset Sums

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array  **`arr`** of integers, return the sums of all subsets in the list.  Return the sums in any order.

**Examples:
**

```
Input: arr[] = [2, 3]
Output: [0, 2, 3, 5]
Explanation: When no elements are taken then Sum = 0. When only 2 is taken then Sum = 2. When only 3 is taken then Sum = 3. When elements 2 and 3 are taken then Sum = 2+3 = 5.
```

```
Input: arr[] = [1, 2, 1]
Output: [0, 1, 1, 2, 2, 3, 3, 4]
Explanation: The possible subset sums are 0 (no elements), 1 (either of the 1's), 2 (the element 2), and their combinations.
```

```
Input: arr[] = [5, 6, 7]
Output: [0, 5, 6, 7, 11, 12, 13, 18]
Explanation: The possible subset sums are 0 (no elements), 5, 6, 7, and their combinations.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-08T13:11:02.803Z  

```py
class Solution:
    def solve(self,index, sum,arr,result):
        if len(arr)==index:
            result.append(sum)
            return
        total=sum+arr[index]
        self.solve(index+1,total,arr,result)
        total=sum
        self.solve(index+1,total,arr,result)
        
        
	def subsetSums(self, arr):
		# code here
		result=[]
		self.solve(0,0,arr,result)
		return result
		
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/subset-sums2234/1)