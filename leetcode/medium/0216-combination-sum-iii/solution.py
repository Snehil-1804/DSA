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
        