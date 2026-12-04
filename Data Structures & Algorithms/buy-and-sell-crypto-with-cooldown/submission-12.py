class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        N = len(prices)
        profit = [ 0 ] * N

        for i in range(1, N):
            profit[i] = profit[i-1] # init

            for d in range(i+1):
                current = prices[i] - prices[d] + (profit[d-2] if d-2 >= 0 else 0)
                if current > profit[i]: profit[i] = current

        return profit[-1]

"""
check
1,3,4,0,4
i,profit
1, 2
2, 3
3, 3
4, 6

profit[i] = max { p[i] - p[d] + profit[d-2] for all d <= i } or profit[d-1] 
stock[i] = stock[d] where d giving max profit 
do you need stock?



3 4 5 1 3 4 10
i, profit, stock
0, (0, N), (0, 3): we only need profit and stock at
1, (1, N), (0, 3)
2, (2, N), (0, 3)
3, (2, N), (1, 1)
4, (3, N), (1, 1)
5, (4, N), (1, 1)
6, (10, N), (1, 1)

AHA! checking with examples details the logic and data tracking
"""