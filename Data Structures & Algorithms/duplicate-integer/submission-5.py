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
        # return result
        # time n^2, space 1 since we don't need any extra space
        
        hashset = set()

        for num in nums: # only iterating through the list once, so time complexity is n
            if num in hashset: # but we are also setting up a hashset so space complexity is also n
                return True
            hashset.add(num)
        return False        































    












         