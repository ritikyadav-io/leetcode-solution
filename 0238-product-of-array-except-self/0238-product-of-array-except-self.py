class Solution:
    def productExceptSelf(self, nums):

        n = len(nums)
        ans = [1] * n

        prefix = 1  # Left side ka product

        for i in range(n):

            ans[i] = prefix    # Left product store karo
            prefix *= nums[i]  # Current element include karo

        suffix = 1  # Right side ka product

        for i in range(n - 1, -1, -1):

            ans[i] *= suffix   # Right product multiply karo
            suffix *= nums[i]  # Suffix update karo

        return ans