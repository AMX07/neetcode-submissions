class Solution:
    def trap(self, height: List[int]) -> int:

        '''
        to cal total rain water trapped, we'll count rain water trapped by each i in 
        height[i]
        
        to do that, we need to know i-1 and i+1, basically need to have 2 bars to "trap" wate
        2 bars > 2 pointers
        '''

        l,r = 0,len(height)-1

        l_bar,r_bar = height[l],height[r]
        
        res = 0
        
        while l<r:
            if l_bar < r_bar:
                l += 1
                l_bar = max(l_bar, height[l])
                res += l_bar - height[l]
            else: 
                r -= 1
                r_bar = max(r_bar,height[r])
                res += r_bar - height[r]
        return res

        