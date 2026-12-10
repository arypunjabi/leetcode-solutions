class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        minCoins = [math.inf] * (amount + 1)
        minCoins[0] = 0

        for coin in coins:
            if coin <= amount:
                minCoins[coin] = 1
        
        for i in range(1, amount + 1):
            for coin in coins:
                if i-coin >= 0:
                    minCoins[i] = min(minCoins[i - coin] + 1, minCoins[i])
        
        return minCoins[amount] if minCoins[amount] != math.inf else -1
    
