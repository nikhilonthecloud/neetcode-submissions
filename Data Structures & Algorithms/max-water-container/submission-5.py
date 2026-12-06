class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # height = [1,7,2,5,4,7,3,6]
        left, right = 0, len(heights) - 1
        area = 0

        while left < right:
            height = min(heights[left], heights[right])
            width = right - left
            area = max(area, abs(height*width))
            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1
        return area