class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:
            result += str(len(s)) + "#" + s
        # print(result)
        return result
        


    def decode(self, s: str) -> List[str]:
        # 4#neet4#code4#love3#you
        
        a,b = 0,0
        result = []
        while a <len(s):
            while (s[b] != "#"):
                b += 1

            lenW = int(s[a:b])
            # print(lenW)

            a = b + 1
            b = a + lenW
            # print(a,b)
            word = s[a:b]

            # print(word)
            result.append(word)
            
            a = b

        return result





