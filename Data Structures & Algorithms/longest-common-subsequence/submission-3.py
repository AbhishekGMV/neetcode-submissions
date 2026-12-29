class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m = len(text1)
        n = len(text2)
        dp = [[0]*(n+1) for _ in range(m+1)]

        # def dfs(i, j):
        #     if i >= m or j >= n:
        #         return 0
        #     if dp[i][j] != 0:
        #         return dp[i][j]

        #     if text1[i] == text2[j]:
        #         dp[i][j] = 1 + dfs(i+1, j+1)
        #         return dp[i][j]

        #     dp[i][j] = max(dfs(i, j+1), dfs(i+1, j))
        #     return dp[i][j]
        dp[m-1][n-1] = 0
        for i in range(m-1, -1, -1):
            for j in range(n-1, -1, -1):
                if text1[i] == text2[j]:
                    dp[i][j] = 1 + dp[i+1][j+1]
                else:
                    dp[i][j] = max(dp[i][j+1], dp[i+1][j])

        return dp[0][0]
