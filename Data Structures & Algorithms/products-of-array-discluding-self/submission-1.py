class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * (len(nums))
        print(output)

        prefix = 1 
        for i in range(len(nums)):
                output[i] = prefix
                prefix *= nums[i]
                print("p",output)


        postfix = 1 
        for i in range((len(nums)-1),-1,-1): #enumerate?
                print(i)
                output[i] *= postfix
                postfix *= nums[i]
                print("pp",output)

            # print(output)
        return output
