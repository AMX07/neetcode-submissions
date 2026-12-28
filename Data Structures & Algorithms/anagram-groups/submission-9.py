class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # count = [0] * 26 10100000001

        
        # print(count,ord('a'))

        freq = defaultdict(list)

        for word in strs:
            count = [0] * 26
            for s in word:
                count[ord(s)-ord('a')] = count[ord(s)-ord('a')] + 1
            
            freq[tuple(count)].append(word)
            
            # if count not in freq:
            #     freq[count] = freq.get(count,0) + 1
            # else:
            #     freq[count]
        return list(freq.values())

        
        
            
             

            

        



        