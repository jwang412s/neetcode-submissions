class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        ans = []

        for i,n in enumerate(nums):
            difference = target - n
            if difference in hashmap:
                ans.append(hashmap[difference])
                ans.append(i)
                return ans
            else:
                hashmap[n] = i
        return []
            