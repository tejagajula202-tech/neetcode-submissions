class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""
        count_t = {}
        best_l = 0
        best_r = 0
        best_len = float('inf')
        for ch in t:
            count_t[ch] = count_t.get(ch, 0) + 1
        count_s = {}
        l = 0
        requried = len(count_t)
        formed = 0
        for r in range(len(s)):
            count_s[s[r]] = count_s.get(s[r], 0) + 1
            if (s[r] in count_t) and (count_s[s[r]] == count_t[s[r]]):
                formed += 1
            while formed == requried:
                if (r - l + 1) < best_len:
                    best_len = r - l + 1
                    best_l = l
                    best_r = r
                count_s[s[l]] -= 1
                if (s[l] in count_t) and (count_s[s[l]] < count_t[s[l]]):
                        formed -= 1
                l += 1
        if best_len == float('inf'):
            return ""
        else:
            return s[best_l: best_r + 1]