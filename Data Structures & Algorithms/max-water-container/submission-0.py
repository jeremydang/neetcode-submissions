class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        currentMax = 0
        while left < right:
            area = (right - left) * min(heights[left], heights[right])
            currentMax = max(currentMax, area)
            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1
        return currentMax