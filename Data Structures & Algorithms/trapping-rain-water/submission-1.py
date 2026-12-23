class Solution:
    def trap(self, height: List[int]) -> int:

        # 2 bars to trap water : 2 pointers

        l,r = 0, len(height)-1

        leftBar,rightBar = height[l], height[r]

        res = 0
        
        while l<r:

            if leftBar < rightBar:
                l += 1
                leftBar = max(leftBar,height[l])
                res += leftBar - height[l]
            
            else:
                r -= 1
                rightBar = max(rightBar,height[r])
                res += rightBar - height[r]
        
        return res





        