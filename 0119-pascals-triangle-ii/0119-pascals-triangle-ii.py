class Solution:
    def getRow(self, rowIndex: int) -> list[int]:

        def fun(n):
            if n == 0:
                return [1]
            if n == 1:
                return [1, 1]
            res = fun(n-1)
            ans = [1]
            for i in range(len(res)-1):
                ans.append(res[i] + res[i+1])
            ans.append(1)
            return ans
        return fun(rowIndex)
        

