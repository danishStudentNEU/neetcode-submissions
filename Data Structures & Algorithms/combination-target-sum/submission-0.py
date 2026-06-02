class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        curset,subset = [],[]
        self.helper(0,curset,subset,target,0,nums)
        return subset
    
    def helper(self,i,curset,subset,target,total,nums):
        if total == target:
            subset.append(curset.copy())
            return
        if i >=len(nums) or total > target:
            return
        
        curset.append(nums[i])
        self.helper(i,curset,subset,target,total+nums[i],nums)
        curset.pop()
        total-=nums[i]

        self.helper(i+1,curset,subset,target,total+nums[i],nums)

        