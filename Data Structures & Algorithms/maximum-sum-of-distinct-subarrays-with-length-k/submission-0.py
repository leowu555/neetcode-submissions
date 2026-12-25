class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        l = 0
        total = 0
        res = 0
        newSet = set()

        for r in range(len(nums)):
            while nums[r] in newSet or r - l + 1 > k:
                newSet.remove(nums[l])
                total -= nums[l]
                l += 1
            newSet.add(nums[r])
            total += nums[r]

            if len(newSet) == k:
                res = max(res, total)
        
        return res
                
