class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""  # Sabse lamba palindrome store karne ke liye

        # Helper function: center se left aur right stretch karo
        def expand(left: int, right: int) -> str:
            # Jab tak boundaries ke andar hain aur dono taraf same letter hai
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1   # Left hath bahar failao
                right += 1  # Right hath bahar failao
            # Loop rukne par ek step extra bahar nikal gaye the, isliye +1 aur right
            return s[left + 1 : right]

        # Har character ko center maan kar check karo
        for i in range(len(s)):
            odd = expand(i, i)       # Odd length ke liye (jaise "aba")
            even = expand(i, i + 1)  # Even length ke liye (jaise "abba")

            # Jo sabse lamba mile, usko 'res' mein save kar lo
            if len(odd) > len(res):
                res = odd
            if len(even) > len(res):
                res = even

        return res
