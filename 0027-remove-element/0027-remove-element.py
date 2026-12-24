class Solution:
    def removeElement(self, nums, val):

        k = 0  # Valid element store karne ki position

        for i in range(len(nums)):

            # Agar element val ke equal nahi hai
            if nums[i] != val:

                nums[k] = nums[i]  # Element aage store karo
                k += 1             # Next position par jao

        return k  # Valid elements ki count