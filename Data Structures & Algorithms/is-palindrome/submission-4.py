class Solution:
    def isPalindrome(self, s: str) -> bool:
        start=0
        end=len(s)-1
        s = s.lower()

        while (start <= end):
            if s[start].isalnum() and s[end].isalnum():
                if s[start] == s[end]:
                    start += 1
                    end += -1
                else:
                    return False    
            else:
                if s[start].isalnum():
                    end += -1
                else:
                    start +=1     
        return True
        

        