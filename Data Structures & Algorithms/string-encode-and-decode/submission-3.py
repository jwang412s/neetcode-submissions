class Solution:

    def encode(self, strs: List[str]) -> str:
        final_str = ""
        for l in strs:
            l1 = len(l)
            final_str += str(l1) + "*" + l

        if len(strs) == 0:
            return ""
        return final_str
        

    def decode(self, s: str) -> List[str]:
        if s == "":
            return []
        ans = []

        state = 0 # 0 num search, 1 str parse

        num = ""
        string = ""
        for char in s:
            if state == 0:
                if char != "*":
                    num += char 
                else:
                    num = int(num)
                    if num == 0:
                        ans.append("")
                        num = ""
                        continue
                    state = 1
            elif state == 1:
                string += char
                num = num - 1
                if num == 0:
                    ans.append(string)
                    state = 0
                    num = ""
                    string = ""

        return ans



                


