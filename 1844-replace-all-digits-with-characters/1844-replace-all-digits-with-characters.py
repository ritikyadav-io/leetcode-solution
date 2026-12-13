class Solution(object):
    def replaceDigits(self, s):
        chars = list(s)
        
        for i in range(1, len(chars), 2):
            prev_char = chars[i - 1]
            shift_num = int(chars[i])
            
            # Letter ko aage shift karna
            new_char = chr(ord(prev_char) + shift_num)
            chars[i] = new_char
            
        return "".join(chars)
