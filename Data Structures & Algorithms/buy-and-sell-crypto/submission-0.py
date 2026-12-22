class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        p=0
        b_p=prices[0]
        for i in range(1,len(prices)):
            if prices[i]<b_p:
                b_p=prices[i]
            if prices[i]-b_p>p:
                p=prices[i]-b_p
        return p
