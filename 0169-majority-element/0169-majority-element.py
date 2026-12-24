class Solution:
    def majorityElement(self, nums):

        count = 0         # Candidate ke votes
        candidate = None  # Majority element ka candidate

        for num in nums:

            # Agar votes zero hain toh naya candidate banao
            if count == 0:
                candidate = num

            # Same element mila toh vote badhao
            if num == candidate:
                count += 1

            # Different element mila toh vote ghatao
            else:
                count -= 1

        return candidate  # Majority element