class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        
        def fun(n):
            if n == 1:
                return True
            if n % 2 or n < 1:
                return False
            return fun(n//2)

        return fun(n)
        
        