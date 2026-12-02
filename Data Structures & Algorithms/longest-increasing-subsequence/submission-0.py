class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {} 
        #key is starting index, 
        #value is the longest subsequence at that index

        def dfs(i):
            if i in memo:
                return memo[i]
            
            res = 1
            
            for j in range (i + 1, len(nums)):
                if nums[j] > nums[i]:
                    res = max(res, 1 + dfs(j))
                
            memo[i] = res
            return res
        
        ans = max(dfs(i) for i in range(len(nums)))
        return ans
            


