class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        result = False
        for x in range (0,len(nums)):
            for y in range (x+1,len(nums)):
                # print(nums[x], nums[y]) # 1
                if nums[x] == nums[y]: #(1,2; 1,3; 1,4)
                    result = True
                    print(nums[x], result, nums[y])    
                    break        
            if (result == True):
                return result
                break
            # else:
            #     return False
        return result
    




         