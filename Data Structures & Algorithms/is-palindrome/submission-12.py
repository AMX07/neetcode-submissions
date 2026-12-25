class Solution:
    def isPalindrome(self, s: str) -> bool:
        '''
        use a two pointers algo

        case insensitive
        ignores non-alphaumeric

        "2tab a cat"

        i = 0
        j = 10
        s[i] = 2
        i = 1
        '''
        
        i,j = 0, len(s)-1
        s = s.upper()
        
        print("starting:",s,i,j)
        
        while i<j:
           
            while i<j and not s[i].isalnum():
                print("i<j",i,j, s[i].isalnum())
                i += 1
            while j>i and not s[j].isalnum():
                print("i>j",i,j, s[j].isalnum())
                j -= 1
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
        print("ending:",s,i,j)
        return True
