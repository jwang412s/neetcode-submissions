class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans = 0
        sellPtr = 0

        for i in range(1, len(prices)):
            temp = prices[i] - prices[sellPtr]
            #print(prices[i])
            if temp > ans:
                ans = temp
            elif temp < ans and prices[i] < prices[sellPtr]:
                sellPtr = i
        return ans
            