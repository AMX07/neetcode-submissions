class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        # i,j = 0,0

        for i in range(len(numbers)):
            diff = target - numbers[i]

            if diff in numbers[(i+1):]:
                print(diff,numbers[(i+1):])
                return [i+1,numbers.index(diff)+1]

        