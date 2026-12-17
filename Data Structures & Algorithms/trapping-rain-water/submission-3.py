class Solution:
    def trap(self, height: List[int]) -> int:
        h_max = max(height)
        max_area = len(height) * h_max - sum(height)

        left_max = 0
        for x in height:
            if x > left_max:
                left_max = x
            if left_max == h_max:
                break
            max_area -= h_max - left_max

        right_max = 0
        for x in reversed(height):
            if x > right_max:
                right_max = x
            if right_max == h_max:
                break
            max_area -= h_max - right_max

        return max_area
