class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if len(nums) <= 2:
            return len(nums)
            
        k = 2  # First two elements are always valid
        
        for i in range(2, len(nums)):
            # Check if nums[i] is different from the element 2 positions back
            if nums[i] != nums[k - 2]:
                nums[k] = nums[i]
                k += 1
                
        return k
