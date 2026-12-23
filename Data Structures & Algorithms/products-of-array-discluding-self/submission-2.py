class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        output = [1 for i in range(len(nums))]
        # [1,2,4,6] 2
        # [1,1,2,8]
        # [1,1,2,8]
        # [48,24,6,1]
        # [48,24,12,8]

        prefix = 1  
        for i in range(len(nums)):
            output[i] = prefix 
            prefix *= nums[i]
        print(output)

        postfix = 1 
        for i in range(len(nums)-1,-1,-1):
            output[i] *= postfix
            postfix *= nums[i]
        '''
        iop
        38
        2
        12448
        0
        '''
        
        
        print(output)

        return output

        