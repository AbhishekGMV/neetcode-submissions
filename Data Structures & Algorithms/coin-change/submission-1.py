class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)
        dp = {}

        def dfs(i, amount):
            if amount == 0:
                return 0
            if i == n:
                return float("inf")
            if (i, amount) in dp:
                return dp[(i, amount)]
            res = float("inf")

            if amount - coins[i] >= 0:
                res = min(res, 1 + dfs(i, amount-coins[i]))
            res = min(res, dfs(i+1, amount))
            dp[(i, amount)] = res
            return dp[(i, amount)]

        res = dfs(0, amount)
        return res if res != float("inf") else -1

