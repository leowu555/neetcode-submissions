class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums = [-n for n in nums]
        heapq.heapify(nums)
        res = []

        while k > 0:
            temp = -heapq.heappop(nums)
            res.append(temp)
            k -= 1
        
        return res[-1]
