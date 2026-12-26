class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # Store elements within the current sliding window
        # Allows O(1) average-time duplicate checking
        newSet = set()

        # Left pointer represents the beginning of the window
        l = 0

        # Move the right pointer through every element
        for r in range(len(nums)):

            # If the index distance exceeds k,
            # remove the element that is now too far away
            if abs(l - r) > k:

                # Remove the leftmost element from the set
                newSet.remove(nums[l])

                # Move the left pointer forward
                l += 1

            # Check whether the current element already exists
            # within the previous k indices
            if nums[r] in newSet:

                # Found a duplicate whose index difference is <= k
                return True

            # Add the current element for future duplicate checks
            newSet.add(nums[r])

        # No duplicates were found within the allowed distance
        return False



