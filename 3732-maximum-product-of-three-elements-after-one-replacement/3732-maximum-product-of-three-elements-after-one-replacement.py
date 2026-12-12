class Solution(object):
    def maxProduct(self, nums):
        nums.sort()
        limit = 10**5
        
        option1 = limit * nums[-1] * nums[-2]
        option2 = limit * nums[0] * nums[1]
        option3 = -limit * nums[0] * nums[-1]
        
        return max(option1, option2, option3)
