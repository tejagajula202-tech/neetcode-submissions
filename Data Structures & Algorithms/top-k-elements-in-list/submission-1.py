class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = {}
        for num in nums:
            if num in freq_dict:
                freq_dict[num] += 1
            else:
                freq_dict[num] = 1
        
        bucket = [[] for _ in range(len(nums) + 1)]
        for key in freq_dict:
            bucket[freq_dict[key]].append(key)

        rev = []
        for i in range(len(bucket) - 1, 0, -1):
            for n in bucket[i]:
                rev.append(n)
                if len(rev) == k:
                    return rev





        