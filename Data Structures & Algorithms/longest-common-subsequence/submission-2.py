class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        R, C = len(text1), len(text2)
        dp = [[0 for _ in range(C+1)] for _ in range(2)] 
        # need only 2 rows and col sentinel

        for r, rv in enumerate(text1): 
            ri, pri = r % 2, (r+1) % 2 # alternate row index

            for c, cv in enumerate(text2):
                ci = c+1 # sentinel, dp shift by 1
                if rv == cv: dp[ri][ci] = dp[pri][ci-1] + 1
                else: dp[ri][c+1] = max(dp[pri][ci], dp[ri][ci-1])

        return max(dp[0][-1], dp[1][-1])