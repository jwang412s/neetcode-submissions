class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        count = 0
        for j in nums:
            if j == 0:
                count+=1
        if count >= 2:
            return [0] * len(nums)
        ans = []

        prefix = [1] * len(nums)
        suffix = [1] * len(nums)

        first_pre = 1
        for i in range(1, len(nums)):
            prefix[i] = prefix[i-1] * nums[i-1]
        for j in range(len(nums)-2, -1, -1):
            suffix[j] = suffix[j+1] * nums[j+1]
        for i in range(len(nums)):
            ans.append(prefix[i] * suffix[i])
        return ans
        


        