class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if n > 0 and n < 1:
            n = int(n ** -1)

        def fun(n):
            if n < 4 and n != 1:
                return False
            if n==1:
                return True
            return fun(n/4)
        
        return fun(n)