class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        print("amount is: ", amount)
        dp = [amount + 1] * (amount +1)
        print("dp is: ", dp)
        dp[0] = 0

        for a in range(1, amount+1):
            for c in coins:
                if a - c >= 0:
                    dp[a] = min(dp[a], 1 + dp[a-c])
        print("dp after is: ", dp)
        return dp[amount] if dp[amount] != amount + 1 else -1
                