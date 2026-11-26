class Solution:
    def calPoints(self, operations: List[str]) -> int:
        list = []
        for i in operations:
            if i == "+":
                temp = list[-1] + list[-2]
                list.append(temp)
            elif i == "D":
                temp = 0
                temp += list[-1] * 2
                list.append(temp)
            elif i == "C":
                list.pop()
            else:
                list.append(int(i))
        return sum(list)