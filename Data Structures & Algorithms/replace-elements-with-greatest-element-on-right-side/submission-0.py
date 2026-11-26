class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        big = 0
        
        for i in range(len(arr)-1,-1,-1):
            if arr[i] > big:
                temp = big
                big = arr[i]
                arr[i] = temp
            elif arr[i] < big:
                arr[i] = big

        arr[-1] = -1  
        return arr