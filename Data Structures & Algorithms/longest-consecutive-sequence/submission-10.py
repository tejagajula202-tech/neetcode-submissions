class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers = set(nums)
        longest = 0

        for num in numbers:
            if (num - 1) in numbers:
                continue
            else:
                lenght = 1
                while (num + lenght) in numbers:
                    lenght +=1
                longest = max(longest, lenght)
        return longest