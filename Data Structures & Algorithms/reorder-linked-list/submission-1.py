# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
          # Edge case:
        # An empty list or a list containing only one node
        # does not need to be reordered.
        if not head or not head.next:
            return

        # ============================================
        # STEP 1: FIND THE MIDDLE OF THE LINKED LIST
        # ============================================

        # slow moves one node at a time.
        slow = head

        # fast moves two nodes at a time.
        # Starting fast one node ahead ensures that the
        # first half is never shorter than the second half.
        fast = head.next

        # Continue while fast can safely move two steps.
        while fast and fast.next:

            # Move slow forward by one node.
            slow = slow.next

            # Move fast forward by two nodes.
            fast = fast.next.next

        # When the loop finishes, slow points to the
        # last node of the first half.

        # The node immediately after slow is the beginning
        # of the second half.
        second = slow.next

        # Disconnect the first half from the second half.
        # We now have two independent linked lists.
        #
        # IMPORTANT: Without disconnecting the two halves,
        # we could accidentally create a cycle when merging.
        slow.next = None

        # ============================================
        # STEP 2: REVERSE THE SECOND HALF
        # ============================================

        # prev represents the previous node.
        # Initially, there is no previous node.
        prev = None

        # Continue until every node in the second half
        # has been reversed.
        while second:

            # Save the next node BEFORE changing second.next.
            # Otherwise, we would lose access to the
            # remaining unprocessed nodes.
            tmp = second.next

            # Reverse the direction of the current node's link.
            # Instead of pointing forward, it points backward.
            second.next = prev

            # Move prev forward to the node we just reversed.
            prev = second

            # Move second forward to the next unprocessed node.
            second = tmp

        # After reversal:
        # prev points to the head of the reversed second half.
        # second is None because we finished traversing it.

        # ============================================
        # STEP 3: MERGE THE TWO HALVES
        # ============================================

        # first points to the beginning of the first half.
        first = head

        # second points to the beginning of the reversed
        # second half.
        second = prev

        # Continue while nodes remain in the second half.
        # The first half is guaranteed to contain at least
        # as many nodes as the second half.
        while second:

            # Save the next unprocessed node in each half
            # before modifying their connections.
            tmp1 = first.next
            tmp2 = second.next

            # Connect the current first-half node
            # to the current second-half node.
            first.next = second

            # Connect the current second-half node
            # to the next first-half node.
            second.next = tmp1

            # Move first to its next unprocessed node.
            first = tmp1

            # Move second to its next unprocessed node.
            second = tmp2

        # The original linked list has now been reordered.
        # No return value is needed because the question
        # requires us to modify the linked list in place.