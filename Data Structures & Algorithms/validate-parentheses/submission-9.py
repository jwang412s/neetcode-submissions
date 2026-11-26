class Solution:
    def isValid(self, s: str) -> bool:
        log = {")":"(", "]":"[", "}":"{"}

        stack = []

        for i in s:
            if i in log and stack != [] and log[i] == stack[-1]:
                stack.pop()
            else:
                stack.append(i)
        
        if stack == []:
            return True
        else:
            return False



        