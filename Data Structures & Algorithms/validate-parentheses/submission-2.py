class Solution:
    def isValid(self, s: str) -> bool:
        dict = {")":"(", "}":"{", "]":"["}
        stack = []
        ans = False

        for i in s:
            if i in dict and stack != [] and dict[i] == stack[-1]:
                stack.pop()
            else:
                stack.append(i)
        
        if stack == []:
            ans = True
        return ans
