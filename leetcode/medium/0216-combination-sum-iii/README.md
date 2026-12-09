# Combination Sum III

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Find all valid combinations of `k` numbers that sum up to `n` such that the following conditions are true:

- Only numbers 1 through 9 are used.
- Each number is used at most once.

Return  *a list of all possible valid combinations*. The list must not contain the same combination twice, and the combinations may be returned in any order.

 

Original
Python3
 **Example 1:** 

```
Input: k = 3, n = 7
Output: [[1,2,4]]
Explanation:
1 + 2 + 4 = 7
There are no other valid combinations.
```

 **Example 2:** 

```
Input: k = 3, n = 9
Output: [[1,2,6],[1,3,5],[2,3,4]]
Explanation:
1 + 2 + 6 = 9
1 + 3 + 5 = 9
2 + 3 + 4 = 9
There are no other valid combinations.

```

 **Example 3:** 

```
Input: k = 4, n = 1
Output: []
Explanation: There are no valid combinations.
Using 4 different numbers in the range [1,9], the smallest sum we can get is 1+2+3+4 = 10 and since 10 > 1, there are no valid combination.

```

 

 **Constraints:** 

- 2 <= k <= 9
- 1 <= n <= 60

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.2 MB (beats 70.99%)  
**Submitted:** 2026-12-09T05:28:36.088Z  

```py
class Solution:
    def solve(self,last,total,subset,result,k,n):
        if total==n and len(subset)==k:
            result.append(subset.copy())
            return
        if total>n or len(subset)>k:
            return
        for i in range(last,10):
            sum=total+i
            subset.append(i)
            self.solve(i+1,sum,subset,result,k,n)
            subset.pop()


    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        subset=[]
        result=[]
        self.solve(1,0,subset,result,k,n)
        return result
        
```

---

[View on LeetCode](https://leetcode.com/problems/combination-sum-iii/)