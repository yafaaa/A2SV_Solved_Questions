class Solution:
    def decodeString(self, s: str) -> str:
        n = len(s)
        def dfs(i):
            num = 0
            curr = ""
            
            if i >= n:
                return "", 0

            while i < n:
                if s[i].isdigit():
                    num = (num * 10) + int(s[i])
                elif s[i] == "[":
                    rs, ni = dfs(i+1)
                    ns, fd =dfs(ni)
                    return curr + num * rs + ns, fd
                elif s[i] == "]":
                    return curr, i+1
                else:
                    curr += s[i]
                i += 1
            return curr, i
            
        return dfs(0)[0]
