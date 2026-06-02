class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        curset = []
        subset = []
        self.helper(1,subset,curset,n,k)
        return subset


    def helper(self,i,subset,curset,n,k):
        if len(curset) == k:
            subset.append(curset.copy())
            return
        if i > n:
            return
        
        curset.append(i)
        self.helper(i+1,subset,curset,n,k)
        curset.pop()

        self.helper(i+1,subset,curset,n,k)
