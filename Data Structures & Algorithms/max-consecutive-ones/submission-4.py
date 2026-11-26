class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        ans = 0
        curr = 0
        for i in nums:
            if i == 1:
                curr += 1
            elif i != 1:
                if curr >= ans:
                    ans = curr
                    curr = 0
                else:
                    curr = 0
        if curr > ans:
            ans = curr
        return ans
