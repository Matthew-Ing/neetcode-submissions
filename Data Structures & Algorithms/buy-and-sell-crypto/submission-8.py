class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        right = 0
        maxPrice = 0

        while right<len(prices):
            price = prices[right]-prices[left]
            maxPrice = max(price, maxPrice)

            if price<0:
                left = right

            right +=1
        return maxPrice