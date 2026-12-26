class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        newSet = set()
        l = 0

        for r in range(len(nums)):
            if r - l > k:
                newSet.remove(nums[l])
                l += 1
            if nums[r] in newSet:
                return True
            newSet.add(nums[r])
        
        return False
