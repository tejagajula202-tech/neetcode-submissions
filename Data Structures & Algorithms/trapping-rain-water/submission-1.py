class Solution:
    def trap(self, height: List[int]) -> int:
        max_area = len(height) * max(height)
        h_max = max(height)
        for num in height:
            max_area = max_area - num
            left_max = 0
        for left_pass in height:
            if left_pass > left_max:
                left_max = left_pass
            max_area = max_area -(h_max - left_max)
            right_max = 0
        for right_pass in reversed(height):
            if right_pass > right_max:
                right_max = right_pass
            max_area = max_area -(h_max - right_max)
        return max_area

