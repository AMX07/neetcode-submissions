class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for word in strs:
            output += str(len(word)) + "#" + word
        # 4#neet4#code4#love3#you
        return output


    def decode(self, s: str) -> List[str]:
        res = []
        i,j = 0,0
        # 4#neet4#code4#love3#you
        while j < (len(s)-1):
            while s[i] != "#":
                i += 1           
            j = i + int(s[j:i]) + 1
            print(j)
            i += 1
            res.append(s[i:j])
            i = j
        return res


        
