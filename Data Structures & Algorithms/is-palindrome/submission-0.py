class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = (len(s) - 1)

        while left < right:
                if not(('A' <= s[left] <= 'Z' or 'a' <= s[left] <= 'z' or '0' <= s[left] <= '9')):
                    left +=1
                    continue
                if not(('A' <= s[right] <= 'Z' or 'a' <= s[right] <= 'z' or '0' <= s[right] <= '9')):
                    right -=1
                    continue
                if s[left].lower() != s[right].lower():
                    return False
                left += 1
                right -= 1
        return True