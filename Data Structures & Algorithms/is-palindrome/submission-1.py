class Solution:
    def isPalindrome(self, s: str) -> bool:

        s=s.lower().replace(" ","")
        sa = [char for char in s if char.isalnum()]      
        ta = sa.copy()
        sa.reverse()
        
        if sa == ta:
            return True
        else:
            return False

        