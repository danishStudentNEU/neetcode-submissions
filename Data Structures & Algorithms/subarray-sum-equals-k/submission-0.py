class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        counts = {0: 1}
        curr_sum = 0
        count = 0
        for x in nums:
            curr_sum += x
            if curr_sum - k in counts:
                count += counts[curr_sum - k]
            counts[curr_sum] = counts.get(curr_sum, 0) + 1
        return count
