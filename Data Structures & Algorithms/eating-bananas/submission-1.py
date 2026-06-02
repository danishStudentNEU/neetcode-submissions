class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, max(piles)
        res= sys.maxsize

        while ( l<=r ):
            mid = (l+r)//2
            totalHours =0
            hoursTakenForEachPile = 0
            for i in range(0,len(piles)):
                hoursTakenForEachPile = math.ceil (float(piles[i]) / mid )
                totalHours = totalHours + hoursTakenForEachPile 
            if ( totalHours <= h) :
                res = min(res, mid)
                r = mid - 1
            else :
                l = mid + 1
            
        return res
        