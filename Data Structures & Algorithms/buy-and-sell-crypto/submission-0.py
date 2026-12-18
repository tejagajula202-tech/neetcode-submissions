class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 0
        max_profit = 0
        for price in prices:
            if prices[r] < prices[l]:
                l = r
            elif prices[r] > prices[l]:
                max_profit = max(max_profit, (prices[r] - prices[l]))
            r +=1
        return max_profit