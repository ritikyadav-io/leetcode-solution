class Solution(object):
    def longestConsecutive(self, nums):
        num_set = set(nums)
        longest = 0

        for num in num_set:
            # Check karo kya 'num' ek naye sequence ka start hai
            if (num - 1) not in num_set:
                current_num = num
                current_streak = 1

                # Jab tak agla number milta jaye, length badhate raho
                while (current_num + 1) in num_set:
                    current_num += 1
                    current_streak += 1

                longest = max(longest, current_streak)

        return longest
