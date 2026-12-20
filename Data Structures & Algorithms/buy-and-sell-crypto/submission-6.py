class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res=0
        curMin=prices[0]
        for i in range(len(prices)):
            if prices[i]<curMin:
                curMin=prices[i]
            res=max(res,prices[i]-curMin)
        return res