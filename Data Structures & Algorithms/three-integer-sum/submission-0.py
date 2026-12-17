class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        triples = []
       
        for idx in range(len(nums)):
            if idx > 0 and nums[idx] == nums[idx - 1]:
                continue

            l = idx + 1
            r = len(nums) - 1
            while l < r:
                tot = nums[l] + nums[r]
                if  tot > (-nums[idx]) :
                    r -= 1
                elif tot < (-nums[idx]):
                    l +=1
                else:
                    triples.append([nums[l],nums[idx],nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
        return triples