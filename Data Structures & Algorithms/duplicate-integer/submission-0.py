class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        countNums = {}


        for n in nums:
            if n not in countNums:
                countNums[n] = 1
            else:
                return True
        return False