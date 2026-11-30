class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash = {}

        for index, num in enumerate(nums):
            val = target - num
            if val in hash:
                return [hash[val], index]
            else:
                hash[num] = hash.get(num, index)
        