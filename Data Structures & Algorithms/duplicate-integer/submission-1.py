class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        ans = False
        hash = {} 

        for index, num in enumerate(nums):
            if num in hash:
                return True
            else:
                hash[num] = index


        return ans