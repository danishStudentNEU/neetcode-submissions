class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        globMax,globMin = nums[0], nums[0]
        curMin,curMax = 0,0
        total = 0
        for n in nums:
            curMin = min(curMin+n,n)
            curMax = max(curMax+n,n)
            total +=n
            globMax = max(globMax,curMax)
            globMin = min(globMin,curMin)
        
        return max(globMax, total - globMin) if globMax > 0 else globMax