class Solution:
    def maxProfit(self, prices: List[int]) -> int:


        left =0
        curMax =0
        cur =0

        for right in range( 1, len(prices)):

            if prices[left]> prices[right]:
                left = right
            else:
                curMax = max(curMax, prices[right]-prices[left])
        
        return curMax
        