class Solution:
    def reverseWords(self, s):

        words = s.split()  # Words alag karo, extra spaces hatao

        words.reverse()    # Words ka order reverse karo

        return " ".join(words)  # Single space se jodo