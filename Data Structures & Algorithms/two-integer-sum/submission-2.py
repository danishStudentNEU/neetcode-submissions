class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap  = {}
        for index in range(len(nums)):
            complimentary = target - nums[index]
            if complimentary not in hashMap:
                hashMap[nums[index]] = complimentary
            else:
                return [nums.index(complimentary),index]
        return -1

