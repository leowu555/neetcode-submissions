class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        newMap = {}

        for i, num in enumerate(nums):
            want = target - num

            if want in newMap:
                return [newMap[want], i]
            else:
                newMap[num] = i
        
        return []