class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        out = [0] * len(nums)

        first = 1
        for i in range(len(nums)):
            out[i] = first
            first *= nums[i]
        
        last=1
        for i in range((len(nums) - 1), -1, -1):
            out[i] *= last
            last *= nums[i]

        return out