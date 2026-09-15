class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        vals = [1] + nums + [1]
        n = len(vals)
        dp = [[0] * n for _ in range(n)]
        for l in range(2,n):
            for i in range(n - l):
                j = i + l
                for k in range(i+1,j):
                    gain = vals[i] * vals[k] * vals[j]
                    total = dp[i][k] + dp[k][j] + gain
                    dp[i][j] = max(dp[i][j], total)
        return dp[0][n-1]

        




# [1,1,2,3,1]




# 