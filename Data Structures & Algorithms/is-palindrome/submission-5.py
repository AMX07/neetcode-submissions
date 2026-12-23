class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        r = ""
        for i in range(len(s)-1,-1,-1):
            if s[i].isalnum():
                r += s[i]
        print (r, r[::-1])
        return (r == r[::-1])
