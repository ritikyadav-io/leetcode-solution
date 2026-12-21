class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        k %= n  # Handle cases where k >= n
        
        def reverse(left: int, right: int) -> None:
            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1
                
        reverse(0, n - 1)      # Step 1: Reverse entire array
        reverse(0, k - 1)      # Step 2: Reverse first k elements
        reverse(k, n - 1)      # Step 3: Reverse remaining elements
