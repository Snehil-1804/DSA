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