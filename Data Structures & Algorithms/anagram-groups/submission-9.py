class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        newMap = {}

        for word in strs:
            newWord = "".join(sorted(word))

            if newWord in newMap:
                newMap[newWord].append(word)
            else:
                newMap[newWord] = [word]
            
        
        return list(newMap.values())