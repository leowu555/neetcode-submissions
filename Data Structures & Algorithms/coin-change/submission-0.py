class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def dfs(i):
            res = float('inf')
            if i < 0:
                return res
            
            if i == 0:
                return 0
            
            if i in memo:
                return memo[i]
            
            for coin in coins:
                if (i - coin) >= 0:
                    res = min(res, 1 + dfs(i - coin))
                memo[i] = res
            return res
        
        ans = dfs(amount)
        return -1 if ans >= float('inf') else ans



            
