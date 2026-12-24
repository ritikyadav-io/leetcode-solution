class Solution:
    def canJump(self, nums):

        reach = 0  # Maximum reachable index

        for i in range(len(nums)):

            # Agar current index tak pahunch hi nahi sakte
            if i > reach:
                return False

            # Maximum kitna aage ja sakte hain
            reach = max(reach, i + nums[i])

        return True