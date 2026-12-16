class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        newMap = {}

        for n in nums:
            if n in newMap:
                newMap[n] += 1
            else:
                newMap[n] = 1
        
        ordered = sorted(newMap, key = newMap.get, reverse = True)

        return ordered[:k]