import math

class Solution:
    def bulbSwitch(self, n: int) -> int:

        # Sirf perfect square wale bulbs ON rahenge
        # n tak kitne perfect squares hain woh return karo
        return math.isqrt(n)