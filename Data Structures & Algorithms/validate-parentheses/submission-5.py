class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        tokens = {"}":"{", ")":"(", "]":"["}

        for c in s:
            if c in "([{":
                stack.append(c)
                continue
            if c in ")]}":
                if stack and tokens[c] == stack[-1]:
                    stack.pop()
                else:
                    return False
            
        return len(stack) == 0

