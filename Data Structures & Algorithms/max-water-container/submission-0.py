class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) -1 
        ar =0
        while left < right :
            h = min(heights[left], heights[right])
            if ar < h*(right -left):
                ar = h*(right -left)
            if h == heights[left]:
                left+=1
            elif h == heights[right]:
                right -=1
        return ar