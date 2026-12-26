class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        s1Count = {}

        s2Count = {}

        l = 0

        for char in s1:
            s1Count[char] = 1 + s1Count.get(char, 0)
        
        for r in range(len(s2)):
            s2Count[s2[r]] = 1 + s2Count.get(s2[r], 0)
        
            while r - l + 1 > len(s1):
                s2Count[s2[l]] -= 1
                if s2Count[s2[l]] == 0:
                    del s2Count[s2[l]]
        
                l += 1

            if s1Count == s2Count:
                return True
        
        return False
