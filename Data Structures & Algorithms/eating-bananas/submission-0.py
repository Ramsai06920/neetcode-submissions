class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        kmax = max(piles)
        s =1 
        res = kmax
        while s <= kmax:
            mid = ((kmax+s)//2)
            hr = 0
            for p in piles:
                hr += math.ceil(p/mid)
            if hr <= h:
                res = min(res , mid)
                kmax = mid -1
            else :
                s = mid +1
        return res
        
        



        