class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
     nums_set = set(nums)
     longest = 0

     for val in nums_set:
        if (val - 1) in nums_set:
            continue
        else:
            lenght = 1
            while (val + lenght) in nums_set:
                lenght +=1
            longest = max(longest, lenght)
     return longest