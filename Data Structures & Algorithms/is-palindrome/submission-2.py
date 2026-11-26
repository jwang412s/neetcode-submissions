class Solution:
    def isPalindrome(self, s: str) -> bool:
        ans = False
        string = ""

        for i in s:
            if i.isalpha() or i.isdigit():
                string += i.lower()
        
        place = len(string)-1

        if string == "" or len(string) ==1:
            return True



        for i in range(len(string)//2):
            if string[i] == string[place]:
                place -= 1
                ans = True
            elif string[i] != string[place]:
                ans = False
                break
        
        return ans 