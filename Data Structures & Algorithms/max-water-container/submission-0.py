class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area=[]
        for i in range(len(heights)):
            for j in range(len(heights)):
                if i!=j:
                    if heights[i]<heights[j]:
                        area.append(heights[i]*abs(i-j))
                    if heights[i]>heights[j] or heights[i]==heights[j]:
                        area.append(heights[j]*abs(i-j))
                
        return max(area)

        