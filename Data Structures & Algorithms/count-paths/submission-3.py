class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0 for _ in range(n+1)] for _ in range(m+1)]

        # def dfs(i, j):
        #     if i == m-1 and j == n-1:
        #         return 1

        #     if i < 0 or i >= m or j < 0 or j >= n:
        #         return 0
            
        #     if memo[i][j] != -1:
        #         return memo[i][j]
            
        #     memo[i][j] = dfs(i+1, j) + dfs(i, j+1)
        #     return memo[i][j]
        dp[m-1][n-1] = 1
        for i in range(m-1, -1, -1):
            for j in range(n-1, -1, -1):
                if i == m-1 and j == n-1:
                    continue
                dp[i][j] += dp[i+1][j] + dp[i][j+1]
        return dp[0][0]