class Solution:
    def sortColors(self, nums: List[int]) -> None:
        length = len(nums)
        count = [0] * 3
        for i in range(0,length) :
            count[nums[i]] +=1

        start=0
        
        for i in range(0,3):


            for j in range(start,start+count[i]):
                nums[j] = i
            start=start+count[i]
        return nums
                
        