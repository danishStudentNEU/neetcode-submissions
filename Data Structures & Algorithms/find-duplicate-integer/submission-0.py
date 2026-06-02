class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        count_list = Counter(nums)
        for i in count_list :
            if count_list[i] > 1:
                return i
        return -1