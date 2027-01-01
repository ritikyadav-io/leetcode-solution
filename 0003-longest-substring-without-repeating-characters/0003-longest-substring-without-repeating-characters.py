class Solution(object):
    def lengthOfLongestSubstring(self, s):
        last_seen = {}   # Har character ka aakhri index yaad rakhne ke liye
        left = 0         # Window ka start point
        max_len = 0      # Ab tak ki sabse lambi valid window

        for right in range(len(s)):
            char = s[right]

            # Step 1: Agar character pehle dekha hai, toh left ko uske aage jump karao
            if char in last_seen:
                left = max(left, last_seen[char] + 1)

            # Step 2: Notebook mein is character ka naya (current) index update karo
            last_seen[char] = right

            # Step 3: Current window ki length nikaalo (right - left + 1)
            max_len = max(max_len, right - left + 1)

        return max_len
