class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mySet = {} # values are matched with the index.
        for num in range(len(nums)):
            diff = target - nums[num]
            if diff in mySet:
                return [nums.index(diff),num]
            else:
                mySet[nums[num]] = num

                  


        