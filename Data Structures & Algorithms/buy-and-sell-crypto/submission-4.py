'''
prices = [10,8,7,5,2]   
           0 1 2 3 4 5 
        if prices are in descing order then just let our profit be 0
        if prices are in acceding order then just buy it day 0 and 
            sell on day (len(prices)-1)


'''

class Solution:
    def maxProfit(self, prices: List[int]) -> int:

            
        l,r = 0,1
        maxP = 0

        while(r<len(prices)):
            if prices[l]<prices[r]:
                profit = prices[r] - prices[l]
                maxP = max(maxP, profit)
            else:
                l = r
            r += 1    
        return maxP
     


        
        