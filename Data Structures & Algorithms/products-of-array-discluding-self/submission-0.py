import math

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        mul = []
        zero_count = nums.count(0)

        if zero_count > 1:
            return [0] * len(nums)

        if zero_count == 1:
            maxp = math.prod(n for n in nums if n != 0)

            for j in range(len(nums)):
                if nums[j] == 0:
                    mul.append(maxp)
                else:
                    mul.append(0)

        else:
            maxp = math.prod(nums)

            for j in range(len(nums)):
                mul.append(maxp // nums[j])

        return mul