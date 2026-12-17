class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l=0
        r=1
        maxx=0
        while r<len(prices):
            diff=prices[r]-prices[l]
            if diff>0:
                maxx=max(maxx,diff)
            else:
                l=r
            
            r+=1

        return maxx
        