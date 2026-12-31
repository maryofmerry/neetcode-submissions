class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = dict()

        for word in strs:
            key = frozenset(Counter(word).items())
            anagrams[key] = anagrams.get(key, []) + [word]

        return list(anagrams.values())