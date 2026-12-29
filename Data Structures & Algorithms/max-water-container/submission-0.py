class Solution:
    def maxArea(self, height: list[int]) -> int:
        parea = 0
        left = 0
        right = len(height) - 1
        
        while left < right:
            h1l = height[left]
            h1r = height[right]
            
            mini = min(h1l, h1r)
            width = right - left
            area = mini * width
            
            if parea < area:
                parea = area
            
            # Move the pointer pointing to the shorter line inward
            if h1l < h1r:
                left += 1
            else:
                right -= 1
                
        return parea