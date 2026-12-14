class Solution:
    def myPow(self, x: float, n: int) -> float:
            
        def fun(x, n):
            if n == 1:
                return x
            if n == 0:
                return 1
            val = fun(x, n//2)
            if n % 2 == 0:
                return val * val

            return x * val * val

        if n < 0:
            return 1 / fun(x, -1*n)
        return fun(x, n)