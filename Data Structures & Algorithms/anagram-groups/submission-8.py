class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:


        '''
        alpha_freq = [0] * 26

        ord('a') = 65
        chr('65') = 65

        case senstive

        '''
       
        output = defaultdict(list)
        
        
        for s in strs:
            count = [0] * 26
            # get the counts of the string
            # print(s)  
            for c in s:
                c = c.upper()
                # print(c,ord(c)-65)
                count[ord(c)-65] +=  1        

            # beware of duplicates?       
            output[tuple(count)].append(s) 
        
        return list(output.values())


            

            






        

        




    




        