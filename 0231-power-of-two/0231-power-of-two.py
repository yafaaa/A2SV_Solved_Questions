import math
class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n < 1:
            return False
        e = int(math.log(n, 2))
        return  2 ** e == n
        