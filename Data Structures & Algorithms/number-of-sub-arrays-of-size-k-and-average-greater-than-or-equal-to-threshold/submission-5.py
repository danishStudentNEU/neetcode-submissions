class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        sum = 0
        res = 0
        L = 0
        for R in range(len(arr)):
            sum+=arr[R]
            if R - L +1 > k:
                sum -= arr[L]
                L+=1
            if R-L +1 == k and sum >= threshold * k:
                res+=1
        return res