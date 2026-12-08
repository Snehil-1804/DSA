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
		