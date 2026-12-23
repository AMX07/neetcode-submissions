class Solution:
    def maxArea(self, heights: List[int]) -> int:

        l,r = 0,len(heights)-1
        max_vol = 0
        
        while l<r:
            width = abs(l-r)
            height = min(heights[l],heights[r])
            vol = width * height
            max_vol = max(vol, max_vol)

            if heights[l] <= heights[r]:
                l +=1
            else:
                r -=1

        
        return max_vol



        