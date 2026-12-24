class Solution:
    def majorityElement(self, nums):

        freq = {}  # Frequency store karne ke liye

        for num in nums:

            # Agar element pehle se dictionary mein hai
            if num in freq:
                freq[num] += 1  # Count badhao
            else:
                freq[num] = 1  # Pehli baar mila hai

            # Agar count half se zyada ho gaya
            if freq[num] > len(nums) // 2:
                return num