class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Initialize both pointers at index 0.
        # We treat each array value as a pointer
        # to the next index in an implicit linked list.
        slow = 0
        fast = 0

        # ============================================
        # PHASE 1: FIND A MEETING POINT INSIDE THE CYCLE
        # ============================================

        # We know a cycle exists because of the
        # constraints given in the question.
        while True:

            # Move slow forward by ONE step.
            # nums[slow] gives us the next index.
            #
            # Equivalent to slow = slow.next
            # in an ordinary linked list.
            slow = nums[slow]

            # Move fast forward by TWO steps.
            #
            # First:  nums[fast]
            # Second: nums[nums[fast]]
            #
            # Equivalent to fast = fast.next.next.
            fast = nums[nums[fast]]

            # If both pointers reach the same index,
            # they have met somewhere inside the cycle.
            #
            # IMPORTANT:
            # This meeting point is not necessarily
            # the entrance to the cycle.
            if slow == fast:
                break

        # ============================================
        # PHASE 2: FIND THE ENTRANCE TO THE CYCLE
        # ============================================

        # Create another pointer starting at index 0.
        slow2 = 0

        # Keep slow at the meeting point discovered
        # during Phase 1.
        #
        # Now move BOTH pointers one step at a time.
        while True:

            # When the two pointers meet again,
            # they must be at the cycle entrance.
            if slow == slow2:

                # The cycle entrance is the duplicate number.
                return slow

            # Move the original slow pointer one step
            # forward from inside the cycle.
            slow = nums[slow]

            # Move slow2 one step forward from the
            # beginning of the implicit linked list.
            slow2 = nums[slow2]