class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minSeen = 101
        profit = 0

        for price in prices:
            if price - minSeen > profit:
                profit = price - minSeen
            if price < minSeen:
                minSeen = price

        return profit