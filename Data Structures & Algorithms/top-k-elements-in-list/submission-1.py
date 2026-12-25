class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        #first we need count the frequencies for each number

        count = {}

        for num in nums:
            count[num] = count.get(num,0) + 1
        
        # now we need to store them in a list 
        # such that they are grouped by their freq

        freq = [[] for _ in range(len(nums)+1)]
        #should be len(nums)+1

        for num,values in count.items():
            # print(freq)
            freq[values].append(num)
            # print(freq)
        
        output = []

        # start,stop,step
        for i in range(len(freq)-1,0,-1):
            for num in freq[i]:
                output.append(num)
                    # print(output)
                if len(output) == k:
                    return output



        