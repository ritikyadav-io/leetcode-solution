class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # Dictionary to store {number: index} we have already visited
        seen = {}

        for i, num in enumerate(nums):
            # 1. Calculate the missing number needed to reach target
            needed = target - num

            # 2. Check if we already saw that missing number
            if needed in seen:
                return [seen[needed], i]

            # 3. Otherwise, save the current number and its index
            seen[num] = i
