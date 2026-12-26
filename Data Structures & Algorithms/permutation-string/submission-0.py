class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # If s1 is longer than s2, a permutation cannot exist
        if len(s1) > len(s2):
            return False

        # Store the required character frequencies of s1
        s1Count = {}

        # Store character frequencies in the current window of s2
        s2Count = {}

        # Initialize the left pointer
        l = 0

        # Build the frequency dictionary for s1
        for char in s1:

            # Increment the character's frequency
            # Default to 0 if the character does not exist yet
            s1Count[char] = 1 + s1Count.get(char, 0)

        # Expand the window by moving the right pointer through s2
        for r in range(len(s2)):

            # Add the incoming character to the window dictionary
            s2Count[s2[r]] = 1 + s2Count.get(s2[r], 0)

            # If the window exceeds the required length,
            # remove the leftmost character to maintain a fixed size
            if r - l + 1 > len(s1):

                # Decrease the frequency of the outgoing character
                s2Count[s2[l]] -= 1

                # Remove the key entirely if its frequency reaches 0
                # This ensures dictionary equality works correctly
                if s2Count[s2[l]] == 0:
                    del s2Count[s2[l]]

                # Move the left pointer forward
                l += 1

            # If both dictionaries contain identical frequencies,
            # the current window is a permutation of s1
            if s1Count == s2Count:
                return True

        # No matching permutation was found
        return False