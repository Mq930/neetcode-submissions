class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l=0
        r=l+1
        maxx=0
        while r<len(prices):
            if prices[r]-prices[l]>0:
                maxx=max(maxx,prices[r]-prices[l])

            else:
                l=r
            r+=1

        return maxx