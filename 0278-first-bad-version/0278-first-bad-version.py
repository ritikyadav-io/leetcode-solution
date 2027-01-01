# The isBadVersion API is already defined for you.
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        left = 1
        right = n
        
        while left < right:
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                right = mid      # mid bad hai, toh answer mid ya usse pehle hai
            else:
                left = mid + 1   # mid good hai, toh answer mid ke baad hai
                
        return left
