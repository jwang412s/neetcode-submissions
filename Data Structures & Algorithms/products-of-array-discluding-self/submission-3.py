class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        count = 0
        for j in nums:
            if j == 0:
                count+=1
        if count >= 2:
            return [0] * len(nums)
        
        
        product = 1
        ans = []
        state = 1
        if 0 in nums:
            state = 0
        
        for i in nums:
            if i == 0:
                continue
            product = product * i
        for i in nums:
            if state == 0 and i !=0:
                ans.append(0)
            elif state ==0 and i == 0:
                ans.append(product)
            elif state == 1:
                ans.append(product//i)
        return ans
        