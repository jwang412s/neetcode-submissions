class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return 1
        nums = sorted(nums)
        wi = 0
        num = 1
        max_num = 1
        for i in range(1,len(nums)):
            if nums[i] == nums[i-1]:
                continue
            if (nums[i] - nums[i-1]) == 1:
                num += 1
            else:
                max_num = max(max_num, num)
                num = 1
                wi = i
        max_num = max(max_num, num)
        return max_num

        