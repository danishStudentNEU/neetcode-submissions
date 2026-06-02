class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        hashmap = {"2": "abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz","0":"+"}
        curset,subset = [],[]
        self.helper(0,curset,subset,digits,hashmap)
        return subset

    def helper(self,i,curset,subset,digits,hashmap):
        if len(curset) == len(digits):
            subset.append("".join(curset))
            return
        
        for char in hashmap[digits[i]]:
            curset.append(char)
            self.helper(i+1,curset,subset,digits,hashmap)
            curset.pop()