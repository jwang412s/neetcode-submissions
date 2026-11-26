class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 3:
            if sum(nums) == 0:
                return [nums]
            else:
                return []
        #nlogn
        nums = sorted(nums)

        #sliding window
        i = 0
        ans = []
        for i in range(len(nums)):
            j = 0
            k = len(nums) - 1
            if i == j:
                j += 1
            if i == k:
                k -= 1
            print(i,j,k)
            while j<k:
                if nums[i] + nums[j] + nums[k] == 0:
                    f = [nums[i],nums[j],nums[k]]
                    f = sorted(f)
                    if f not in ans:
                        ans.append(f)
                    j += 1
                    k -= 1
                elif (nums[i] + nums[j] + nums[k]) < 0:
                    j += 1
                else:
                    k -= 1
                if i == j:
                    j += 1
                if i == k:
                    k -= 1
        return ans
        