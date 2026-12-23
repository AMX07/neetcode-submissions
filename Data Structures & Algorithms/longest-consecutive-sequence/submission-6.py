class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        store = nums
        # print(store)
        longest = 0

        for num in store:
            if (num-1) not in store:
                length = 0
                # print(num)
                while ((num) in store):
                    length += 1
                    num += 1                 
                longest = max(length,longest)
            


        return longest        


        