class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        T, S = len(t), len(s)
        dp = [[ 0 for _ in range(S) ] for _ in range(T)] # opt: only 2 rows

        # first row is special since no dependency
        count = 0
        for si in range(S):
            if s[si] == t[0]: count += 1
            dp[0][si] = count

        for ti in range(1, T):
            count = 0
            for si in range(ti, S):
                if s[si] == t[ti]: count += dp[ti-1][si-1]
                dp[ti][si] = count

        return dp[-1][-1]