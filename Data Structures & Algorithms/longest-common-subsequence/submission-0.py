class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        R, C = len(text1), len(text2)
        dp = [[0 for _ in range(C)] for _ in range(R)] # need only 2 rows

        for r, rv in enumerate(text1): 
            for c, cv in enumerate(text2):
                if rv == cv: 
                    prev = dp[r-1][c-1] if r-1 >= 0 and c-1 >= 0 else 0
                    dp[r][c] = prev + 1
                else:
                    prevr = dp[r-1][c] if r-1 >=0 else 0
                    prevc = dp[r][c-1] if c-1 >=0 else 0
                    dp[r][c] = max(prevr, prevc)

        return dp[-1][-1]