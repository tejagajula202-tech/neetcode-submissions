class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = {}
        l = 0
        best = 0
        for r in range(len(s)):
            if s[r] in freq:
                freq[s[r]] += 1
            else:
                freq[s[r]] = 1
            if ((r - l + 1) - max(freq.values())) > k:
                freq[s[l]] -= 1
                l += 1
            best = max(best, (r - l + 1))
        return best