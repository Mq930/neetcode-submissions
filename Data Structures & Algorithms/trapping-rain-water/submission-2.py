class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        
        l=0
        r=len(height)-1
        maxleft=height[l]
        maxright=height[r]
        total=0
        while l<r:
            if maxleft<=maxright:
                l+=1
                maxleft=max(maxleft,height[l])
                total+=max(0,maxleft-height[l])

            else:
                r-=1
                maxright=max(maxright,height[r])
                total+=max(0,maxright-height[r])

        return total
        
        