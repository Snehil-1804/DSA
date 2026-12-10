# Letter Combinations of a Phone Number

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a string containing digits from `2-9` inclusive, return all possible letter combinations that the number could represent. Return the answer in  **any order**.

A mapping of digits to letters (just like on the telephone buttons) is given below. Note that 1 does not map to any letters.

 

Original
Python3
 **Example 1:** 

```
Input: digits = "23"
Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]

```

 **Example 2:** 

```
Input: digits = "2"
Output: ["a","b","c"]

```

 

 **Constraints:** 

- 1 <= digits.length <= 4
- digits[i] is a digit in the range ['2', '9'].

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.1 MB (beats 89.60%)  
**Submitted:** 2026-12-10T13:24:10.198Z  

```py
class Solution:
    def solve(self,index,subset,digits,result):
        if index>=len(digits):
            result.append("".join(subset))
            return
        char_map = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz"
}
        for ch in char_map[digits[index]]:
            subset.append(ch)
            self.solve(index+1,subset,digits,result)
            subset.pop()

    def letterCombinations(self, digits: str) -> list[str]:
        result=[]
        subset=[]
        self.solve(0,subset,digits,result)
        return result
```

---

[View on LeetCode](https://leetcode.com/problems/letter-combinations-of-a-phone-number/)