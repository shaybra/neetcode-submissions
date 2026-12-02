from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        theDictWeNeed = defaultdict(list)

        for i, word in enumerate(strs):
            letterCount = [0] * 26
            for char in word:
                letterCount[ord(char) - ord('a')] = letterCount[ord(char) - ord('a')] + 1
            
            theDictWeNeed[tuple(letterCount)].append(word)

        return list(theDictWeNeed.values())
