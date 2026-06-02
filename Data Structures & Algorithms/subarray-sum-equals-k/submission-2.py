class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixSum = defaultdict(int)
        prefixSum[0] = 1
        output = 0
        curSum = 0

        for i in range(len(nums)):
            curSum += nums[i]

            if curSum - k in prefixSum:
                output+= prefixSum[curSum - k]
                
            
            prefixSum[curSum] += 1
        return output