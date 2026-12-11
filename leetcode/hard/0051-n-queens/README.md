# N-Queens

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

The  **n-queens**  puzzle is the problem of placing `n` queens on an `n x n` chessboard such that no two queens attack each other.

Given an integer `n`, return  *all distinct solutions to the  **n-queens puzzle***. You may return the answer in  **any order**.

Each solution contains a distinct board configuration of the n-queens' placement, where `'Q'` and `'.'` both indicate a queen and an empty space, respectively.

 

Original
Python3
 **Example 1:** 

```
Input: n = 4
Output: [[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
Explanation: There exist two distinct solutions to the 4-queens puzzle as shown above

```

 **Example 2:** 

```
Input: n = 1
Output: [["Q"]]

```

 

 **Constraints:** 

- 1 <= n <= 9

## Solution

**Language:** Python  
**Runtime:** 9 ms (beats 87.97%)  
**Memory:** 19.6 MB (beats 62.26%)  
**Submitted:** 2026-12-11T14:22:28.845Z  

```py

class Solution:
    def solve(self, col, board, ans, leftrow, upperDiagonal, lowerDiagonal, n):
        if col == n:
            ans.append(board[:])
            return

        for row in range(n):
            if (leftrow[row] == 0 and
                lowerDiagonal[row + col] == 0 and
                upperDiagonal[n - 1 + col - row] == 0):

                board[row] = board[row][:col] + "Q" + board[row][col+1:]

                leftrow[row] = 1
                lowerDiagonal[row + col] = 1
                upperDiagonal[n - 1 + col - row] = 1

                self.solve(col + 1, board, ans, leftrow, upperDiagonal, lowerDiagonal, n)

                board[row] = board[row][:col] + "." + board[row][col+1:]

                leftrow[row] = 0
                lowerDiagonal[row + col] = 0
                upperDiagonal[n - 1 + col - row] = 0

    def solveNQueens(self, n: int) -> list[list[str]]:
        ans = []
        board = ["." * n for _ in range(n)]
        leftrow = [0] * n
        upperDiagonal = [0] * (2 * n - 1)
        lowerDiagonal = [0] * (2 * n - 1)

        self.solve(0, board, ans, leftrow, upperDiagonal, lowerDiagonal, n)

        return ans

```

---

[View on LeetCode](https://leetcode.com/problems/n-queens/)