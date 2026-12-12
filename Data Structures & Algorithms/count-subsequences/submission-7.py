class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        T, S = len(t), len(s)
        dp = [[ 0 for _ in range(S) ] for _ in range(2)] 

        # first row is special since no dependency
        count = 0
        for si in range(S):
            if s[si] == t[0]: count += 1
            dp[0][si] = count

        for ti in range(1, T):
            ri, pri = ti % 2, (ti + 1)%2
            count = 0
            # reset dp[ri]
            for si in range(S): dp[ri][si] = 0

            for si in range(ti, S):
                if s[si] == t[ti]: count += dp[pri][si-1]
                dp[ri][si] = count

        return dp[(T + 1)%2][-1]