class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        # result = False
        # x,y = 0,0
        # for x in range(0,len(nums)): 
        #     for y in range(x+1,len(nums)):
        #         print(nums[x],nums[y])
        #         if nums[x] == nums[y]:
        #             result = True
        #             return result
        # return resul
        
        hashset = set()
    

        for num in nums:
            if num in hashset:
                return True
            hashset.add(num)
        return False        































    












         