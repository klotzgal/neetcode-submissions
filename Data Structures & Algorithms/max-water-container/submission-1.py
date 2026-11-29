class Solution:
    def maxArea(self, heights: List[int]) -> int:
        p1, p2, res = 0, len(heights) - 1, 0

        while p1 < p2:
            amount = (heights[p1] if heights[p1] < heights[p2] else heights[p2]) * (p2 - p1)
            if amount > res:
                res = amount

            if heights[p1] > heights[p2]:
                p2 -= 1
            else:
                p1 += 1
        
        return res






