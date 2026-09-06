class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = []
        l = 0
        r = len(heights) - 1

        while l < r:
            area.append(min(heights[l], heights[r]) * (r - l))

            if heights[l] > heights[r]:
                r -= 1
            elif heights[l] < heights[r]:
                l += 1
            else:
                l += 1  # move one pointer when equal

        return max(area)
