class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = defaultdict(list) # keeps the keys to the words associated

        for word in strs:
            key = str(sorted(word))
            dict[key].append(word)

        anagrams = []
        for key in dict:
            anagrams.append(dict[key])

        return anagrams

