class Solution:
    def canJump(self, nums):
        max_reach = 0
        for i, jump in enumerate(nums):
            if i > max_reach:
                return False  # Yahan tak pahunch hi nahi sakte
            max_reach = max(max_reach, i + jump)
        return True
