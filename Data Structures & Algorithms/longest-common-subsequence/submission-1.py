class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        R, C = len(text1), len(text2)
        dp = [[0 for _ in range(C)] for _ in range(2)] # need only 2 rows

        for r, rv in enumerate(text1): 
            ri, pri = r % 2, (r+1) % 2 # alternate row index

            for c, cv in enumerate(text2):
                if rv == cv: 
                    prev = dp[pri][c-1] if c-1 >= 0 else 0
                    dp[ri][c] = prev + 1
                else:
                    prevr = dp[pri][c]
                    prevc = dp[ri][c-1] if c-1 >=0 else 0
                    dp[ri][c] = max(prevr, prevc)

        return max(dp[0][-1], dp[1][-1])