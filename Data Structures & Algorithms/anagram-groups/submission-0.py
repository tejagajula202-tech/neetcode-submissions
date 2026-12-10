class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        allcount = []
        for word in strs:
            word_count = {}
            for ch in word:
                if ch in word_count:
                    word_count[ch] +=1
                else:
                    word_count[ch] = 1
            allcount.append(word_count)

        groups = {}

        for i, word_count in enumerate(allcount):
            key = frozenset(word_count.items()) 
    
            if key in groups:
                groups[key].append(strs[i])
            else:
                groups[key] = [strs[i]]


        return list(groups.values())
            