class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        result = False
        x,y = 0,0

        for x in range(0,len(nums)):
            for y in range(x+1,len(nums)):
                #print(nums[x],nums[y], x, y)
                if nums[x] == nums[y]:
                    result = True
                    return result

        return result            


'''
[1, 2, 3, 4]

[1, 2, 3, 4]

'''





























    












         