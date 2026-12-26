class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # A permutation must have exactly the same length as s1.
        # If s1 is longer than s2, it is impossible for s2
        # to contain a permutation of s1.
        if len(s1) > len(s2):
            return False

        # Store the required frequency of each character in s1.
        # Example: s1 = "aab" → {"a": 2, "b": 1}
        # This dictionary remains unchanged throughout the algorithm.
        s1Count = {}

        # Store the frequency of each character in the current
        # sliding window of s2. This dictionary changes whenever
        # a character enters or leaves the window.
        s2Count = {}

        # Initialize the left pointer, which represents
        # the starting index of our current window.
        l = 0

        # Iterate through every character in s1
        # to build our target frequency dictionary.
        for char in s1:

            # .get(char, 0) retrieves the current frequency of char.
            # If char does not exist, it returns 0 instead of an error.
            # Add 1 because we have encountered another occurrence.
            s1Count[char] = 1 + s1Count.get(char, 0)

        # Iterate through s2 using the right pointer.
        # Each iteration expands the window by one character.
        for r in range(len(s2)):

            # Add the incoming character at the right pointer
            # by incrementing its frequency in the window dictionary.
            s2Count[s2[r]] = 1 + s2Count.get(s2[r], 0)

            # Calculate the current window length using r - l + 1.
            # We add 1 because both l and r are inclusive.
            #
            # Since every permutation must have length len(s1),
            # shrink the window whenever it becomes too large.
            while r - l + 1 > len(s1):

                # s2[l] is the leftmost character leaving the window.
                # Subtract 1 from its frequency because we are
                # removing one occurrence of that character.
                s2Count[s2[l]] -= 1

                # If its frequency reaches 0, the character
                # no longer exists inside the current window.
                #
                # Delete the key entirely because Python considers
                # {"a": 1} and {"a": 1, "b": 0} different dictionaries.
                if s2Count[s2[l]] == 0:
                    del s2Count[s2[l]]

                # Move the left pointer forward by one position
                # to restore the required window size.
                l += 1

            # Compare the target dictionary with the window dictionary.
            #
            # If both dictionaries contain exactly the same characters
            # with exactly the same frequencies, the current window
            # must be a permutation of s1.
            #
            # Dictionary equality ignores insertion order.
            # Example: {"a": 1, "b": 1} == {"b": 1, "a": 1}
            if s1Count == s2Count:

                # We only need to find one valid permutation,
                # so immediately return True.
                return True

        # If we finish examining every possible window in s2
        # without finding matching frequencies, no permutation exists.
        return False