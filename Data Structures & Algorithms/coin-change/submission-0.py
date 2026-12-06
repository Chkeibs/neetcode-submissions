class Solution:
    def coinChange(self, coins, amount):
        dp = [float("inf")] * (amount + 1)

        dp[0] = 0

        for a in range(1, amount + 1):

            for coin in coins:

                if coin <= a:
                    dp[a] = min(
                        dp[a],
                        1 + dp[a - coin]
                    )

        if dp[amount] == float("inf"):
            return -1

        return dp[amount]