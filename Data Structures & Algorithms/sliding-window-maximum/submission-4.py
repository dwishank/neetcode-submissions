from collections import deque
from typing import List

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        candidate_positions = deque()
        window_maximums = []

        for current_position, current_number in enumerate(nums):
            # kick smaller numbers
            while candidate_positions and nums[candidate_positions[-1]] < current_number:
                candidate_positions.pop()

            # add the newcomer
            candidate_positions.append(current_position)

            # expire the old front
            window_start = current_position - k + 1
            if candidate_positions[0] < window_start:
                candidate_positions.popleft()

            # record the max
            if window_start >= 0:
                window_maximums.append(nums[candidate_positions[0]])

        return window_maximums