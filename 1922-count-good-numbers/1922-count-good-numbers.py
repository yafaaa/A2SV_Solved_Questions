class Solution:
    def countGoodNumbers(self, n: int) -> int:
        mod = 10 ** 9 + 7
        def pow(b, e):    
            if e == 0:
                return 1
            if e == 1:
                return b
            if e == 2:
                return b * b

            mid = e // 2
            val = pow(b, e//2)
            if e % 2 == 0:
                return (val * val) % mod
            else:
                return  (val * val * b) % mod

        e = p = n//2 # mid

        if n % 2 != 0:
            e = p + 1

        mod = 10 ** 9 + 7
        
        return (pow(5, e) * pow(4, p)) % mod
        
                
