class Solution:
    def search(self, nums: List[int], target: int) -> int:


        lower = 0
        upper = len(nums) - 1
        

        while (lower<=upper):
            
            mid = int((lower + upper)/2)
            print(lower, mid, upper)
            if nums[mid] < target:
                lower = mid +1
            if  nums[mid] > target:
                upper = mid -1
            if  nums[mid] == target:
                return mid       

        return -1




