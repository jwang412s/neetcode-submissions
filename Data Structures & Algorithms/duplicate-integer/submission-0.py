class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        ans = False
        hashmap = {}
        for i, n in enumerate(nums):
            if n in hashmap:
                ans = True
                print(hashmap)
                return ans
            else:
                hashmap[n] = i
        return ans

        