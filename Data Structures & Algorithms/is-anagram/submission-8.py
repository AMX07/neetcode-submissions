class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return (False)
        
        myDict = {}
        myDict1 = {}
        for i in range(len(s)):
            myDict[s[i]] = 1 + myDict.get(s[i],0)
            myDict1[t[i]] = 1 + myDict1.get(t[i],0)
            
        
        print(myDict,myDict1)
        return (myDict == myDict1)
        