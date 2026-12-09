class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        newMap = {}

        for word in strs:
            key = "".join(sorted(word))

            if key in newMap:
                newMap[key].append(word)
            else:
                newMap[key] = [word]
            
        
        return list(newMap.values())