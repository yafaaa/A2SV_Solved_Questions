class Solution:
    def decodeString(self, s: str) -> str:
        curr = ""
        num = 0
        stack = []
        
        for ch in s:
            if ch.isdigit():
                num = (num * 10) + int(ch)
            elif ch == "[":
                stack.append((num, curr))
                num = 0
                curr = ""
            elif ch == "]":
                pn, pc = stack.pop()
                curr = pc + pn * curr
            else:
                curr += ch
        return curr


