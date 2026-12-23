class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        
        # act,pots,tops
        # a1b0c1,,,,,,
        #[0] * 26

        freq = defaultdict(list)
        

        for word in strs:
            clist = [0] * 26 #[000000...0]
            for c in word:
                clist[ord('a')-ord(c)] += 1 #lookback
                #[101000000...1]
            
            freq[tuple(clist)].append(word)
        #[[101000000...1]:act,cat]
        return freq.values()





        
        