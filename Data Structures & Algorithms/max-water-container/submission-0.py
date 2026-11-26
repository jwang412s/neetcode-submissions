class Solution:
    def maxArea(self, heights: List[int]) -> int:
        h = heights
        if len(h) == 2:
            return min(h[0],h[1])
        l = 0
        r = len(h) - 1
        area = 0
        while l<r:
            tmp_area = min(h[l],h[r]) * (r-l)
            area = max(area,tmp_area)
            if h[l] < h[r]:
                l += 1
            else:
                r -= 1
        return area