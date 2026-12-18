class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        l = 0
        ana = {}
        ana2 = {}
        for i in range(len(s1)):
            ana[s1[i]] = ana.get(s1[i], 0) + 1
            ana2[s2[i]] = ana2.get(s2[i], 0) + 1
        if ana == ana2:
            return True

        for r in range(len(s1), len(s2)):
            ana2[s2[r]] = ana2.get(s2[r], 0) + 1
            ana2[s2[l]] -= 1
            if ana2[s2[l]] == 0:
                del ana2[s2[l]]
            l +=1
            if ana == ana2:
                return True
        return False



