class Solution:
    def isPalindrome(self, s: str) -> bool:

        
        left = 0
        right = len(s)-1 

        while left < right:

            # increament only if non-alphanumeric
            while left < right and not s[left].isalnum():
                left +=1

            while left < right and not s[right].isalnum():
                right -=1
            # check for  left =! right, while being case-insensitive

            if left < right and (s[right].upper() != s[left].upper()):
                return False

            left += 1
            right -= 1

        return True


        