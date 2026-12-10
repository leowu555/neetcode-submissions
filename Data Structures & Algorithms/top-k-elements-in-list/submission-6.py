class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}

        for n in nums:
            if n in dic:
                dic[n] += 1
            else:
                dic[n] = 1
        
        ordered = sorted(dic, key = dic.get, reverse = True)

        return ordered[:k]