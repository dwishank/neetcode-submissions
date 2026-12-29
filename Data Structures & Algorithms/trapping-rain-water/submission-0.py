class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)

        if n == 0:
            return 0

        left = [0] * n
        right = [0] * n

        maxlh = height[0]
        maxrh = height[n - 1]

        # Calculate maximum height from left
        for i in range(n):
            maxlh = max(maxlh, height[i])
            left[i] = maxlh

        # Calculate maximum height from right
        for j in range(n - 1, -1, -1):
            maxrh = max(maxrh, height[j])
            right[j] = maxrh

        # Calculate trapped water
        watertrap = 0

        for k in range(n):
            watertrap += min(left[k], right[k]) - height[k]

        return watertrap