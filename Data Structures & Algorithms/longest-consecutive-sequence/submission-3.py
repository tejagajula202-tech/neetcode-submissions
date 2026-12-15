class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        sorted_list = sorted(set(nums))
        val = []
        j=0
        if len(sorted_list) == 0:
            return 0
        if len(sorted_list) == 1:
            return 1
        for i in range(len(sorted_list) - 1):
                    if (sorted_list[i] + 1) == sorted_list[i+1]:
                        j += 1
                    else:
                        val.append(j+1)
                        j=0
        val.append(j+1)
        sor_val = sorted(val, reverse = True)
        j = sor_val[0]
        return j