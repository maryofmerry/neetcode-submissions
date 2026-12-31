class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)

        for word in strs:
            key = frozenset(Counter(word).items())
            anagrams[key].append(word)

        return list(anagrams.values())