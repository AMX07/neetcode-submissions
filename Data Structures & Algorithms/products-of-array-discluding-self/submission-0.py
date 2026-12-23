class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        
        for i in range(len(nums)):
            b = 1
            for a in (nums[:i] + nums[i+1:]):
                b *= a
            output.append(b)   
        return(output)

            
        