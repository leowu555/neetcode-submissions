"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # Map each original node to its corresponding copied node.
        # Map None to None to handle empty pointers automatically.
        oldToCopy = {None: None}

        # Start traversing from the original head.
        cur = head

        # FIRST PASS: Create a copy of every original node.
        while cur:

            # Create a completely new node with the same value.
            copy = Node(cur.val)

            # Store the relationship between original and copied node.
            oldToCopy[cur] = copy

            # Move to the next original node.
            cur = cur.next

        # Reset cur to the beginning for the second traversal.
        cur = head

        # SECOND PASS: Connect the copied nodes.
        while cur:

            # Retrieve the copied version of the current node.
            copy = oldToCopy[cur]

            # Connect its next pointer to the corresponding COPY
            # of the original node's next node.
            copy.next = oldToCopy[cur.next]

            # Connect its random pointer to the corresponding COPY
            # of the original node's random node.
            copy.random = oldToCopy[cur.random]

            # Move to the next original node.
            cur = cur.next

        # Return the copied version of the original head.
        return oldToCopy[head]