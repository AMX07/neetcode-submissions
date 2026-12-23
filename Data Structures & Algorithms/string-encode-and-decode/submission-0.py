
class Solution:

    def encode(self, strs: list[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res
        

    def decode(self, s: str) -> list[str]:
        # 4#neet4#code4#love3#you
        
        res = []
        i = 0
        while i < len(s): # ?
            j = i # ?

            while s[j] != '#':
                j += 1
            # print(s[i:j])
            
            lenght = int(s[i:j])
            # print(lenght)
            
            i = j + lenght + 1
            # print(s[i])
            j += 1
            res.append(s[j:i])
        
        
        return res
