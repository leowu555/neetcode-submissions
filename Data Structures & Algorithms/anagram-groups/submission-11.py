class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        newMap = {}

        for word in strs:
            new = "".join(sorted(word))
            if new in newMap:
                newMap[new].append(word)
            else:
                newMap[new] = [word]
        
        return list(newMap.values())