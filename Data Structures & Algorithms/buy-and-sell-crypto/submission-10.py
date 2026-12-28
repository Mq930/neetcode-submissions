class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxx=0
        l=0
        r=1

        while r<len(prices):
            if prices[l]>prices[r]:
                l=r
                r+=1

            elif prices[l]<prices[r]:
                maxx=max(maxx,prices[r]-prices[l])
                r+=1

            else:
                r+=1

        return maxx