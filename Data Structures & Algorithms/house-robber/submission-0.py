class Solution:
    def rob(self, nums: List[int]) -> int:
    #best[i] = max(best[i-1], num[i] + best[i - 2])
        prev, cur = 0, 0
        for n in nums:
            temp = max(cur, n + prev)
            prev = cur
            cur = temp
        
        return cur